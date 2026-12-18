
from gpiozero import DistanceSensor
import requests
import time

SERVER = "http://127.0.0.1:5000/sensore"

# Collegamento sensore HC-SR04
sensore = DistanceSensor(
    echo=18,
    trigger=17,
    max_distance=4
)

while True:
    # Lettura distanza in metri
    distanza = sensore.distance * 100

    print("Distanza:", round(distanza, 2), "cm")

    dati = {
        "distanza": distanza
    }

    try:
        risposta = requests.post(SERVER, json=dati)
        print("Server:", risposta.json())

    except requests.exceptions.RequestException:
        print("Server non raggiungibile")

    time.sleep(1)
