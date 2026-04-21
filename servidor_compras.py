from flask import Flask, request, jsonify

app = Flask(__name__)

# 1. Endpoint para Pagar 
@app.route('/pagar', methods=['POST'])
def pagar():
    datos = request.json
    # Extraemos los parámetros que pide la práctica [cite: 10, 11, 12, 13, 14]
    numero_tarjeta = datos.get('numero_tarjeta')
    monto = datos.get('monto')
    nombre = datos.get('nombre')
    codigo_cvv = datos.get('codigo_CVV')

    # Simulación lógica: Si el monto es menor a 5000, aceptamos el pago [cite: 29, 30]
    if monto < 5000:
        return jsonify({"exitoso": True, "mensaje": "TRANSACCIÓN EXITOSA"})
    else:
        return jsonify({"exitoso": False, "mensaje": "FALLÓ LA TRANSACCIÓN"})

# 2. Endpoint para Comprar 
@app.route('/comprar', methods=['POST'])
def comprar():
    datos = request.json
    # Parámetros solicitados [cite: 18, 20, 21, 22, 23]
    id_producto = datos.get('id_producto')
    precio = datos.get('precio')
    cantidad = datos.get('numero_productos')
    total = datos.get('total')

    # Simulación: Si hay stock (id_producto 101 existe), es exitoso [cite: 34, 35]
    if id_producto == 101:
        return jsonify({"exitoso": True, "mensaje": "COMPRA EXITOSA"})
    else:
        return jsonify({"exitoso": False, "mensaje": "FALLÓ LA COMPRA"})

if __name__ == '__main__':
    app.run(port=5000, debug=True)