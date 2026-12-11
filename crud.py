

import os
from getpass import getpass
from pprint import pprint
from datetime import datetime
from pymongo import MongoClient

# Conexión a MongoDB Atlas
uri = os.environ.get("MONGO_URI") or getpass(
    "Cadena de conexión de Atlas: "
)

cliente = MongoClient(uri)
db = cliente["mercabox"]

# CREATE: Crear un cliente nuevo
print("\n===== CREATE: CREAR CLIENTE =====")

nuevo_cliente = {
    "_id": "cli_prueba_crud",
    "nombre": "Cliente de prueba",
    "email": "prueba@correo-ejemplo.com",
    "region": "Metropolitana",
    "fecha_registro": datetime.now().isoformat()
}

resultado = db.clientes.insert_one(nuevo_cliente)

print("Cliente creado:", resultado.inserted_id)


# READ: Consultar el cliente creado
print("\n===== READ: CONSULTAR CLIENTE =====")

documento = db.clientes.find_one(
    {"_id": "cli_prueba_crud"}
)

pprint(documento)


# UPDATE: Actualizar el precio de un producto
print("\n===== UPDATE: ACTUALIZAR PRODUCTO =====")

producto = db.productos.find_one({"_id": "prod_1"})

print("Producto:", producto["nombre"])
print("Precio anterior:", producto["precio"])

resultado = db.productos.update_one(
    {"_id": "prod_1"},
    {"$set": {"precio": 44990}}
)

print("Documentos modificados:", resultado.modified_count)

producto_actualizado = db.productos.find_one(
    {"_id": "prod_1"}
)

print("Precio actualizado:", producto_actualizado["precio"])


# DELETE: Eliminar el cliente creado
print("\n===== DELETE: ELIMINAR CLIENTE =====")

resultado = db.clientes.delete_one(
    {"_id": "cli_prueba_crud"}
)

print("Clientes eliminados:", resultado.deleted_count)

print("Cliente después de eliminar:",
      db.clientes.find_one({"_id": "cli_prueba_crud"}))

print("\n===== VALIDACION FINAL =====")
print("Total clientes:", db.clientes.count_documents({}))
print("Total productos:", db.productos.count_documents({}))
print("Total pedidos:", db.pedidos.count_documents({}))

cliente.close()

print("\nOperaciones CRUD finalizadas.")
