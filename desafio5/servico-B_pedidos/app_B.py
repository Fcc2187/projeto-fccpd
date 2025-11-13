from flask import Flask, jsonify

app = Flask(__name__)

_ORDERS = [
    {"id": 101, "item": "Laptop", "usuario_id": 1},
    {"id": 102, "item": "Mouse", "usuario_id": 2},
    {"id": 103, "item": "Teclado", "usuario_id": 1},
]

@app.route('/orders', methods=['GET'])
def get_orders():
    print("LOG: Servico B (Pedidos) foi chamado.")
    return jsonify(_ORDERS)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)