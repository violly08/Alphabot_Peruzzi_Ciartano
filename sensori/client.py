from gpiozero import DistanceSensor
import socket
import time

SERVER_IP = "192.168.1.117"  # IP del dispositivo server
SERVER_PORT = 5000

# Collegamento sensore HC-SR04
sensore = DistanceSensor(
    echo=18,
    trigger=17,
    max_distance=4
)

while True:
    # Lettura distanza in centimetri
    distanza = sensore.distance * 100

    print("Distanza:", round(distanza, 2), "cm")

    try:
        # Creazione connessione socket TCP
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        client.connect((SERVER_IP, SERVER_PORT))

        # Invio distanza al server
        messaggio = str(round(distanza, 2))
        client.sendall(messaggio.encode("utf-8"))

        # Ricezione risposta
        risposta = client.recv(1024).decode("utf-8")
        print("Server:", risposta)

        client.close()

    except ConnectionRefusedError:
        print("Server non raggiungibile")

    except OSError as errore:
        print("Errore socket:", errore)

    time.sleep(1)