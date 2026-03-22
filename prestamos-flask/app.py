from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

PORT = 5000
CATALOGO_URL = "http://localhost:3000"

prestamos = []

@app.route('/prestamos', methods=['GET'])
def obtener_prestamos():
    return jsonify(prestamos)

@app.route('/prestamo', methods=['POST'])
def crear_prestamo():
    data = request.get_json()

    usuario = data.get('usuario')
    libro_id = data.get('libroId')

    if not usuario or libro_id is None:
        return jsonify({'mensaje': 'Faltan datos: usuario o libroId'}), 400

    try:
        respuesta = requests.get(f"{CATALOGO_URL}/libros/{libro_id}")
    except Exception as e:
        return jsonify({
            'mensaje': 'No se pudo conectar con el servicio de catálogo',
            'error': str(e)
        }), 500

    if respuesta.status_code != 200:
        return jsonify({'mensaje': 'El libro no existe en catálogo'}), 404

    libro = respuesta.json()

    if libro['stock'] <= 0:
        return jsonify({'mensaje': 'El libro no tiene disponibilidad'}), 400

    nuevo_prestamo = {
        'usuario': usuario,
        'libroId': libro_id,
        'titulo': libro['titulo']
    }

    prestamos.append(nuevo_prestamo)

    return jsonify({
        'mensaje': 'Préstamo registrado correctamente',
        'prestamo': nuevo_prestamo
    }), 201

if __name__ == '__main__':
    app.run(port=5000, debug=True)