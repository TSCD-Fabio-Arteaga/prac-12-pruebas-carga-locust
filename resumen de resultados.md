# Resumen de resultados (percentiles y errores)

Latencias en milisegundos, medidas por Locust. Equipo: Windows 11, AMD Ryzen 7 6800HS; generador,
servicio y Prometheus en la misma máquina.

| Prueba | Peticiones | Fallos | % error | RPS | p50 | p90 | p95 | p99 | máx. |
|---|---|---|---|---|---|---|---|---|---|
| Base con `localhost` (10 u.) | 386 | 0 | 0,0 | 2,5 | 2027 | 2027 | 2100 | 2100 | 2106 |
| Base (10 u.) | 646 | 0 | 0,0 | 5,0 | 3 | 3 | 3 | 4 | 16 |
| Carga media (100 u.) | 5074 | 0 | 0,0 | 47,9 | 3 | 4 | 5 | 10 | 30 |
| Estrés (500 u.) | 51201 | 20097 | 39,3 | 244,6 | 6 | 12 | 16 | 33 | 78 |
| R2 base (10 u.) | 649 | 0 | 0,0 | 4,9 | 3 | 3 | 3 | 4 | 16 |
| R2 estrés (500 u.) | 51283 | 19969 | 38,9 | 245,1 | 5 | 12 | 15 | 31 | 140 |
| R3 estrés, Waitress (500 u.) | 47228 | 0 | 0,0 | 244,5 | 3 | 4 | 5 | 25 | 50 |

## Por ruta (R2 y R3)

| Prueba | Ruta | Peticiones | Fallos | p50 | p95 | p99 |
|---|---|---|---|---|---|---|
| R2 base | `/factorial` | 452 | 0 | 3 | 3 | 4 |
| R2 base | `/health` | 197 | 0 | 3 | 3 | 4 |
| R2 estrés | `/factorial` | 38439 | 14953 | 5 | 15 | 30 |
| R2 estrés | `/health` | 12844 | 5016 | 5 | 15 | 41 |
| R3 estrés | `/factorial` | 35409 | 0 | 3 | 5 | 23 |
| R3 estrés | `/health` | 11819 | 0 | 3 | 5 | 28 |

## Errores observados

Único tipo de error: `[WinError 10048] Solo se permite un uso de cada dirección de socket
(protocolo/dirección de red/puerto)`. Se produce en el generador de carga al abrir la conexión,
así que la petición no llega al servicio.

## Cuello de botella probable

Agotamiento de puertos efímeros TCP. El servidor de desarrollo de Flask responde con
`Connection: close`, cada petición abre una conexión nueva y el puerto queda en `TIME_WAIT`.
Rango dinámico: 16384 puertos; al terminar R2 estrés había 15671 conexiones en `TIME_WAIT`.
Con Waitress (keep-alive) quedaron 68 y no hubo fallos.
