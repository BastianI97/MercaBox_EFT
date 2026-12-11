
import os
from getpass import getpass
from pprint import pprint
from pymongo import MongoClient

# Conexión segura a MongoDB Atlas
uri = os.environ.get("MONGO_URI") or getpass(
    "Cadena de conexión de Atlas: "
)

cliente = MongoClient(uri)
db = cliente["mercabox"]

# Q1: Filtro y proyección
print("\n===== Q1: PEDIDOS COMPLETADOS DE UN CLIENTE =====")

resultado = db.pedidos.find(
    {
        "cliente_id": "cli_169",
        "estado": "Completado"
    },
    {
        "_id": 0,
        "fecha": 1,
        "estado": 1
    }
)

for documento in resultado:
    pprint(documento)


# Q2: Cinco productos con más unidades vendidas
print("\n===== Q2: TOP 5 PRODUCTOS =====")

pipeline = [
    {"$match": {"estado": "Completado"}},
    {"$unwind": "$items"},
    {
        "$group": {
            "_id": "$items.producto_id",
            "unidades_vendidas": {
                "$sum": "$items.cantidad"
            }
        }
    },
    {"$sort": {"unidades_vendidas": -1}},
    {"$limit": 5},
    {
        "$lookup": {
            "from": "productos",
            "localField": "_id",
            "foreignField": "_id",
            "as": "producto"
        }
    },
    {"$unwind": "$producto"},
    {
        "$project": {
            "_id": 0,
            "producto": "$producto.nombre",
            "unidades_vendidas": 1
        }
    }
]

for documento in db.pedidos.aggregate(pipeline):
    pprint(documento)


# Q3: Total vendido por mes
print("\n===== Q3: VENTAS POR MES =====")

pipeline = [
    {"$match": {"estado": "Completado"}},
    {"$unwind": "$items"},
    {
        "$group": {
            "_id": {"$substrBytes": ["$fecha", 0, 7]},
            "total_vendido": {
                "$sum": {
                    "$multiply": [
                        "$items.cantidad",
                        {"$toDouble": "$items.precio_unitario"}
                    ]
                }
            }
        }
    },
    {"$sort": {"_id": 1}}
]

for documento in db.pedidos.aggregate(pipeline):
    pprint(documento)


# Q4: Cantidad de pedidos por región
print("\n===== Q4: PEDIDOS POR REGION =====")

pipeline = [
    {
        "$lookup": {
            "from": "clientes",
            "localField": "cliente_id",
            "foreignField": "_id",
            "as": "cliente"
        }
    },
    {"$unwind": "$cliente"},
    {
        "$group": {
            "_id": "$cliente.region",
            "cantidad_pedidos": {"$sum": 1}
        }
    },
    {"$sort": {"cantidad_pedidos": -1}}
]

for documento in db.pedidos.aggregate(pipeline):
    pprint(documento)

cliente.close()

print("\nConsultas finalizadas correctamente.")
