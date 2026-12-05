from flask import Flask, request
from markupsafe import escape
from prometheus_client import start_http_server, Summary, Counter

app = Flask(__name__)

## @brief Tiempo empleado en procesar las peticiones.
REQUEST_TIME = Summary('request_processing_seconds', 'Time spent processing request')
## @brief Total de peticiones HTTP por endpoint.
REQUEST_COUNT = Counter('http_requests_total', 'Total de peticiones HTTP', ['endpoint'])


@app.route('/hello')
@REQUEST_TIME.time()
def hello():
    """
    @brief Saluda al usuario.

    @param name (str) Nombre del usuario, recibido por query string.
    @return str Mensaje de saludo con el nombre escapado (evita XSS).
    """
    REQUEST_COUNT.labels(endpoint='/hello').inc()
    name = request.args.get('name', 'mundo')
    return f'Hello, {escape(name)}!'


if __name__ == '__main__':
    start_http_server(8000)
    app.run(host='0.0.0.0', port=5000)
