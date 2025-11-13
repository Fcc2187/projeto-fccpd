import os
from flask import Flask, jsonify, make_response
import requests

app = Flask(__name__)

SERVICO_A_URL = os.environ.get('SERVICO_A_URL')

if not SERVICO_A_URL:
    print("Erro: Variavel de ambiente SERVICO_A_URL nao definida.")
    SERVICO_A_URL = "http://localhost:5001"

@app.route('/')
def home():
    return "Servico B: Processador de Usuarios. Tente /processed-users"

@app.route('/processed-users', methods=['GET'])
def get_processed_users():
    print(f"LOG: Servico B foi chamado. Tentando contatar Servico A em {SERVICO_A_URL}/users")
    
    try:
        response = requests.get(f"{SERVICO_A_URL}/users")
        response.raise_for_status() 
        
        users_data = response.json()
        
        processed_list = []
        for user in users_data:
            ano = user['membro_desde'].split('-')[0] 
            processed_list.append(
                f"O usuario {user['nome']} (ID: {user['id']}) esta ativo desde {ano}."
            )
            
        print("LOG: Dados processados com sucesso.")
        return jsonify(processed_list)

    except requests.exceptions.ConnectionError:
        print(f"Erro: Nao foi possivel conectar ao Servico A em {SERVICO_A_URL}")
        return make_response(jsonify({"error": "Servico de usuarios indisponivel"}), 503)
    except Exception as e:
        print(f"Erro inesperado: {e}")
        return make_response(jsonify({"error": str(e)}), 500)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)