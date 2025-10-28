from flask import Flask, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# 🔗 Conexión directa al contenedor MongoDB en Docker (expuesto al puerto local 27017)
MONGO_URI = "mongodb://admin:1234PA*@localhost:27017/"

try:
    client = MongoClient(MONGO_URI)
    db = client["proyecto_db"]
    db.list_collection_names()  # Test de conexión
    print("✅ Conectado correctamente a MongoDB (Docker)")
except Exception as e:
    print("❌ Error conectando a MongoDB:", e)

@app.route("/")
def home():
    try:
        db.list_collection_names()
        return jsonify({"mensaje": "✅ Flask conectado correctamente a MongoDB (Docker)"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("🚀 Iniciando servidor Flask...")
    app.run(host="0.0.0.0", port=5000)
