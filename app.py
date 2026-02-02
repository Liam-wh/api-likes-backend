import os
from flask import Flask, jsonify
from flask_cors import CORS
from supabase import create_client, Client

app = Flask(__name__)
CORS(app)

# Credenciales de Supabase (las sacaremos de variables de entorno)
SUPABASE_URL = os.environ.get('SUPABASE_URL')
SUPABASE_KEY = os.environ.get('SUPABASE_KEY')
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

@app.route('/api/likes', methods=['GET'])
def get_likes():
    # Consultamos el registro con ID 1
    response = supabase.table('likes_table').select('count').eq('id', 1).execute()
    count = response.data[0]['count'] if response.data else 0
    return jsonify({"count": count})

@app.route('/api/likes', methods=['POST'])
def add_like():
    # Primero obtenemos el valor actual
    response = supabase.table('likes_table').select('count').eq('id', 1).execute()
    current_count = response.data[0]['count']
    
    # Incrementamos y actualizamos
    new_count = current_count + 1
    supabase.table('likes_table').update({'count': new_count}).eq('id', 1).execute()
    
    return jsonify({"count": new_count, "status": "success"})

@app.route('/')
def index():
    return "API de William con Supabase activa y permanente!"

if __name__ == '__main__':
    app.run()