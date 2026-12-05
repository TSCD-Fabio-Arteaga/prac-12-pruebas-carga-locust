# Parámetros de ejecución

Herramienta: Locust 2.48.0, interfaz web (`locust`, http://localhost:8089), un solo proceso.
`wait_time = between(1, 3)` en todos los usuarios. Host: `http://127.0.0.1:5000`
(salvo la primera ejecución, con `http://localhost:5000`).

La duración es la efectiva (peticiones / RPS medio del CSV de Locust); las pruebas se pararon a mano.

| Prueba | Script | Servidor | Usuarios | Spawn rate (usuarios/s) | Duración aprox. |
|---|---|---|---|---|---|
| Base con `localhost` | enunciado | Flask (desarrollo) | 10 | 2 | 155 s |
| Base | enunciado | Flask | 10 | 2 | 129 s |
| Carga media | enunciado | Flask | 100 | 10 | 106 s |
| Estrés | enunciado | Flask | 500 | 50 | 209 s |
| R2 base | `locustfile.py` | Flask | 10 | 2 | 132 s |
| R2 estrés | `locustfile.py` | Flask | 500 | 50 | 209 s |
| R3 estrés | `locustfile.py` | Waitress | 500 | 50 | 193 s |

`locustfile.py` define `CalculatorUser` (peso 3, `/factorial?number=1..10`) y `MonitorUser`
(peso 1, `/health`). La ruta `/health` se añadió al servicio:

```python
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})
```

Variante de R3 (mismo servicio sobre Waitress 3.0.2):

```python
from waitress import serve
from factorial_service import app, start_http_server

if __name__ == '__main__':
    start_http_server(8001, addr='127.0.0.1')
    serve(app, host='127.0.0.1', port=5000, threads=8, connection_limit=1000)
```
