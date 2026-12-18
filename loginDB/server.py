import socket
import json

SERVER_IP = "0.0.0.0"
SERVER_PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((SERVER_IP, SERVER_PORT))
server.listen(5)

print("Server AlphaBot in ascolto...")

while True:
    connessione, indirizzo = server.accept()

    try:
        dati = connessione.recv(4096).decode("utf-8")
        dati = json.loads(dati)

        percorso = dati["percorso"]
        username = dati["username"]
        password = dati["password"]

        if percorso == "/registrazione":
            print("Richiesta di registrazione")
            print("Username:", username)

            risposta = {
                "messaggio": "Registrazione ricevuta"
            }

        elif percorso == "/login":
            print("Richiesta di login")
            print("Username:", username)

            risposta = {
                "messaggio": "Login ricevuto"
            }

        else:
            risposta = {
                "errore": "Operazione non valida"
            }

        connessione.sendall(
            json.dumps(risposta).encode("utf-8")
        )

    except (ValueError, KeyError, json.JSONDecodeError):
        connessione.sendall(
            json.dumps({"errore": "Dati non validi"}).encode("utf-8")
        )

    finally:
        connessione.close()