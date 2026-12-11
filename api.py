
import os
from getpass import getpass
from flask import Flask, jsonify
from pymongo import MongoClient

# Conexion a MongoDB Atlas
uri = os.environ.get("MONGO_URI") or getpass(
    "Cadena de conexión de Atlas: "
)

conexion = MongoClient(uri)
db = conexion["mercabox_analitica"]

app = Flask(__name__)


# Endpoint 1: Indicadores del negocio
@app.route("/kpis", methods=["GET"])
def kpis():

    pipeline = [
        {"$match": {"estado": "Completado"}},
        {
            "$group": {
                "_id": None,
                "ventas_totales": {"$sum": "$total"},
                "ticket_promedio": {"$avg": "$total"}
            }
        }
    ]

    ventas = list(db.pedidos_limpios.aggregate(pipeline))

    pipeline_indicadores = [
        {
            "$group": {
                "_id": None,
                "tasa_conversion": {"$avg": "$completado"},
                "clientes_nuevos": {"$avg": "$cliente_nuevo"}
            }
        }
    ]

    indicadores = list(
        db.pedidos_limpios.aggregate(pipeline_indicadores)
    )

    return jsonify({
        "ventas_totales": round(
            ventas[0]["ventas_totales"], 2
        ),
        "ticket_promedio": round(
            ventas[0]["ticket_promedio"], 2
        ),
        "tasa_conversion_pct": round(
            indicadores[0]["tasa_conversion"] * 100, 2
        ),
        "pedidos_clientes_nuevos_pct": round(
            indicadores[0]["clientes_nuevos"] * 100, 2
        )
    })


# Endpoint 2: Top 5 productos por monto vendido
@app.route("/top-productos", methods=["GET"])
def top_productos():

    pipeline = [
        {
            "$group": {
                "_id": "$producto",
                "monto_vendido": {"$sum": "$monto"}
            }
        },
        {"$sort": {"monto_vendido": -1}},
        {"$limit": 5},
        {
            "$project": {
                "_id": 0,
                "producto": "$_id",
                "monto_vendido": 1
            }
        }
    ]

    resultado = list(
        db.detalle_ventas.aggregate(pipeline)
    )

    return jsonify(resultado)


# Iniciar servidor local
if __name__ == "__main__":
    conexion.admin.command("ping")
    print("Conexion exitosa con MongoDB Atlas")
    app.run(host="127.0.0.1", port=5000, debug=False)
