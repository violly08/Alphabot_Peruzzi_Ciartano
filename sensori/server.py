import socket

SERVER_IP = "0.0.0.0"
SERVER_PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((SERVER_IP, SERVER_PORT))
server.listen(5)

print("Server AlphaBot in ascolto...")

while True:
    connessione, indirizzo = server.accept()

    try:
        dati = connessione.recv(1024).decode("utf-8")

        if dati:
            distanza = float(dati)

            print("Distanza ricevuta:", distanza, "cm")

            connessione.sendall(
                "Distanza ricevuta correttamente".encode("utf-8")
            )

    finally:
        connessione.close()