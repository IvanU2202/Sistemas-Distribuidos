import requests

url_base = "http://localhost:5000"

# Prueba 1: Pagar [cite: 28]
datos_pago = {
    "numero_tarjeta": 123456789,
    "monto": 1000,
    "nombre": "Juan Perez",
    "codigo_CVV": 456
}
res_pago = requests.post(f"{url_base}/pagar", json=datos_pago)
print(f"Resultado Pago: {res_pago.json()['mensaje']}") # [cite: 31, 32, 33]

# Prueba 2: Comprar [cite: 34]
datos_compra = {
    "id_producto": 101,
    "precio": 250,
    "numero_productos": 4,
    "total": 1000
}
res_compra = requests.post(f"{url_base}/comprar", json=datos_compra)
print(f"Resultado Compra: {res_compra.json()['mensaje']}") # [cite: 38, 39]