from flask import Flask, jsonify

app = Flask(__name__)

_USERS = [
    {"id": 1, "nome": "Alice", "membro_desde": "2021-01-15"},
    {"id": 2, "nome": "Bob", "membro_desde": "2022-03-10"},
    {"id": 3, "nome": "Charlie", "membro_desde": "2020-11-01"}
]

@app.route('/')
def home():
    return "Servico A: API de Usuarios. Tente /users"

@app.route('/users', methods=['GET'])
def get_users():
    print("LOG: Servico A foi consultado. Retornando lista de usuarios.")
    return jsonify(_USERS)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)