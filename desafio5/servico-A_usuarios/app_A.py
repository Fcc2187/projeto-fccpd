from flask import Flask, jsonify

app = Flask(__name__)

_USERS = [
    {"id": 1, "nome": "Alice"},
    {"id": 2, "nome": "Bob"},
]

@app.route('/users', methods=['GET'])
def get_users():
    print("LOG: Servico A (Usuarios) foi chamado.")
    return jsonify(_USERS)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)