"""R1: dos tipos de usuario con pesos distintos y rutas distintas.

CalculatorUser (peso 3) pide factoriales; MonitorUser (peso 1) comprueba /health.
Con N usuarios, Locust crea 3N/4 del primero y N/4 del segundo.
"""
import random

from locust import HttpUser, between, task


class CalculatorUser(HttpUser):
    weight = 3
    wait_time = between(1, 3)  # mismo ritmo que el script del enunciado

    @task
    def calculate_factorial(self):
        number = random.randint(1, 10)
        # name agrupa las 10 URL en una sola fila de estadisticas
        with self.client.get(f"/factorial?number={number}",
                             name="/factorial?number=[1-10]",
                             catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"HTTP {response.status_code}: {response.error}")
            elif response.json().get("number") != number:
                response.failure("la respuesta no corresponde al numero pedido")


class MonitorUser(HttpUser):
    weight = 1
    wait_time = between(1, 3)

    @task
    def health(self):
        self.client.get("/health")
