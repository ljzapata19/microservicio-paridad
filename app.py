from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/verificar_paridad', methods=['GET'])
def verificar_paridad():
    try:
        # Obtenemos el número desde los parámetros de la URL (?numero=...)
        numero = float(request.args.get('numero'))
        
        # Lógica trivial: ¿es divisible por 2?
        es_par = numero % 2 == 0
        tipo = "par" if es_par else "impar"
        
        return jsonify({
            "numero": numero,
            "es_par": es_par,
            "mensaje": f"El número {numero} es {tipo}"
        })
    except (TypeError, ValueError):
        # Manejo de error si el parámetro no es un número o falta
        return jsonify({"error": "Por favor, proporciona un parámetro 'numero' válido"}), 400

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
