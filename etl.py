
import os
from getpass import getpass
import pandas as pd
from pymongo import MongoClient

# ==========================================
# EXTRACCION
# ==========================================

uri = os.environ.get("MONGO_URI") or getpass(
    "Cadena de conexión de Atlas: "
)

conexion = MongoClient(uri)

origen = conexion["mercabox"]
destino = conexion["mercabox_analitica"]

clientes = pd.DataFrame(list(origen.clientes.find()))
productos = pd.DataFrame(list(origen.productos.find()))
pedidos = pd.DataFrame(list(origen.pedidos.find()))

print("\n===== EXTRACCION =====")
print("Clientes:", len(clientes))
print("Productos:", len(productos))
print("Pedidos originales:", len(pedidos))


# ==========================================
# T1: ELIMINAR PEDIDOS DUPLICADOS
# ==========================================

antes = len(pedidos)

pedidos = pedidos.drop_duplicates(
    subset=["cliente_id", "fecha"],
    keep="first"
).copy()

print("\n===== T1: PEDIDOS DUPLICADOS =====")
print("Antes:", antes)
print("Después:", len(pedidos))
print("Duplicados eliminados:", antes - len(pedidos))


# ==========================================
# T2: NORMALIZAR REGIONES
# ==========================================

print("\n===== T2: NORMALIZACION DE REGIONES =====")
print("Regiones antes:", clientes["region"].nunique())

clientes["region"] = (
    clientes["region"].str.strip().str.title()
)

print("Regiones después:", clientes["region"].nunique())
print(sorted(clientes["region"].unique()))


# ==========================================
# T4: CONVERTIR FECHAS
# ==========================================

print("\n===== T4: CONVERSION DE FECHAS =====")
print("Tipo original:", pedidos["fecha"].dtype)

pedidos["fecha"] = pd.to_datetime(pedidos["fecha"])
pedidos["mes"] = pedidos["fecha"].dt.strftime("%Y-%m")

clientes["fecha_registro"] = pd.to_datetime(
    clientes["fecha_registro"]
)

print("Tipo convertido:", pedidos["fecha"].dtype)
print("Fechas convertidas:", len(pedidos))
print("Meses:", sorted(pedidos["mes"].unique()))


# ==========================================
# PREPARAR CAMPOS Y RELACIONES
# ==========================================

pedidos = pedidos.rename(
    columns={"_id": "pedido_id"}
)

clientes = clientes.rename(
    columns={
        "_id": "cliente_id",
        "nombre": "cliente_nombre"
    }
)

productos = productos.rename(
    columns={
        "_id": "producto_id",
        "nombre": "producto"
    }
)

pedidos["campana"] = pedidos["campana"].fillna(
    "Sin campaña"
)


# ==========================================
# T5: DESANIDAR ITEMS
# ==========================================

detalle = pedidos.explode("items").reset_index(drop=True)

items = pd.json_normalize(detalle["items"])

detalle = pd.concat(
    [detalle.drop(columns=["items"]), items],
    axis=1
)


# ==========================================
# T3: CONVERTIR PRECIOS A NUMEROS
# ==========================================

print("\n===== T3: CONVERSION DE PRECIOS =====")

precios_texto = detalle["precio_unitario"].map(
    lambda valor: isinstance(valor, str)
).sum()

print("Precios almacenados como texto:", precios_texto)

detalle["precio_unitario"] = pd.to_numeric(
    detalle["precio_unitario"],
    errors="raise"
)

print("Tipo convertido:", detalle["precio_unitario"].dtype)
print("Precios numéricos:", len(detalle))


# ==========================================
# T5: CRUZAR COLECCIONES
# ==========================================

detalle = detalle.merge(
    productos[["producto_id", "producto", "categoria"]],
    on="producto_id",
    how="left",
    validate="many_to_one"
)

detalle = detalle.merge(
    clientes[["cliente_id", "region"]],
    on="cliente_id",
    how="left",
    validate="many_to_one"
)

pedidos = pedidos.merge(
    clientes[
        [
            "cliente_id",
            "cliente_nombre",
            "region",
            "fecha_registro"
        ]
    ],
    on="cliente_id",
    how="left",
    validate="many_to_one"
)

print("\n===== T5: DESANIDAMIENTO Y CRUCES =====")
print("Pedidos:", len(pedidos))
print("Items desanidados:", len(detalle))
print("Items sin producto:", detalle["producto"].isna().sum())
print("Pedidos sin cliente:", pedidos["cliente_nombre"].isna().sum())

assert detalle["producto"].notna().all()
assert pedidos["cliente_nombre"].notna().all()


# ==========================================
# T6: CALCULAR METRICAS
# ==========================================

detalle["monto"] = (
    detalle["cantidad"] * detalle["precio_unitario"]
)

totales = detalle.groupby(
    "pedido_id", as_index=False
)["monto"].sum()

totales = totales.rename(
    columns={"monto": "total"}
)

pedidos = pedidos.merge(
    totales,
    on="pedido_id",
    how="left",
    validate="one_to_one"
)

pedidos["completado"] = (
    pedidos["estado"] == "Completado"
).astype(int)

pedidos["cliente_nuevo"] = (
    pedidos["fecha_registro"].dt.year == 2025
).astype(int)

print("\n===== T6: CALCULO DE METRICAS =====")
print("Totales calculados:", pedidos["total"].notna().sum())
print("Pedidos completados:", pedidos["completado"].sum())
print("Pedidos de clientes nuevos:", pedidos["cliente_nuevo"].sum())


# ==========================================
# PREPARAR COLECCIONES ANALITICAS
# ==========================================

pedidos_limpios = pedidos[
    [
        "pedido_id",
        "cliente_id",
        "cliente_nombre",
        "region",
        "fecha",
        "mes",
        "estado",
        "campana",
        "total",
        "completado",
        "cliente_nuevo"
    ]
].copy()

detalle_ventas = detalle[
    detalle["estado"] == "Completado"
][
    [
        "pedido_id",
        "mes",
        "region",
        "campana",
        "producto",
        "categoria",
        "cantidad",
        "precio_unitario",
        "monto"
    ]
].copy()


# ==========================================
# VALIDACION ANTES DE CARGAR
# ==========================================

assert pedidos_limpios["pedido_id"].is_unique
assert pedidos_limpios["region"].nunique() == 7
assert not pedidos_limpios.isna().any().any()
assert not detalle_ventas.isna().any().any()

registros_pedidos = pedidos_limpios.to_dict("records")
registros_detalle = detalle_ventas.to_dict("records")

# Convertir fechas Pandas a datetime de Python
for registro in registros_pedidos:
    registro["fecha"] = registro["fecha"].to_pydatetime()


# ==========================================
# CARGA EN MONGODB ATLAS
# ==========================================

print("\n===== CARGA ANALITICA =====")

for nombre, registros in [
    ("pedidos_limpios", registros_pedidos),
    ("detalle_ventas", registros_detalle)
]:
    destino[nombre].delete_many({})

    if registros:
        destino[nombre].insert_many(registros)

    print(nombre, ":", destino[nombre].count_documents({}))


# ==========================================
# VALIDACION FINAL
# ==========================================

print("\n===== RESULTADOS FINALES =====")

print("Pedidos originales:", origen.pedidos.count_documents({}))
print("Pedidos limpios:", len(pedidos_limpios))
print("Detalle de ventas:", len(detalle_ventas))
print("Regiones normalizadas:", pedidos_limpios["region"].nunique())

print("\nETL finalizado correctamente.")

conexion.close()
