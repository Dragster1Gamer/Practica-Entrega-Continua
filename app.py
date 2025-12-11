from flask import Flask

app = Flask(__name__)

@app.route('/')
def hola_mundo():
    return '<h1>¡Hola Mundo desde mi app en Docker!</h1><p>¡Entrega Continua en acción!</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)