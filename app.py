from flask import Flask, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)

CORS(app)

# Nombre del archivo donde guardaremos el conteo
DATA_FILE = 'likes_count.json'

# Función auxiliar para leer el conteo
def read_likes():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump({"count": 0}, f)
        return 0
    with open(DATA_FILE, 'r') as f:
        data = json.load(f)
        return data.get("count", 0)

# Función auxiliar para guardar el conteo
def save_likes(new_count):
    with open(DATA_FILE, 'w') as f:
        json.dump({"count": new_count}, f)

# RUTA 1: GET (Obtener el número actual de likes)
@app.route('/api/likes', methods=['GET'])
def get_likes():
    count = read_likes()
    return jsonify({"count": count})

# RUTA 2: POST (Dar un like - incrementar)
@app.route('/api/likes', methods=['POST'])
def add_like():
    current_count = read_likes()
    new_count = current_count + 1
    save_likes(new_count)
    return jsonify({"count": new_count, "status": "success"})

# Ruta de inicio simple
@app.route('/')
def index():
    return "API de LiamDev funcionando!"

if __name__ == '__main__':
    
    app.run(debug=True, port=5000)