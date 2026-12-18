import socket
import json

SERVER_IP = "192.168.1.117"
SERVER_PORT = 5000

print("1 - Registrazione")
print("2 - Login")

scelta = input("Scegli un'opzione: ")

username = input("Username: ")
password = input("Password: ")

if scelta == "1":
    percorso = "/registrazione"
elif scelta == "2":
    percorso = "/login"
else:
    print("Scelta non valida")
    exit()

dati = {
    "percorso": percorso,
    "username": username,
    "password": password
}

try:
    # Creazione socket
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connessione al server
    client.connect((SERVER_IP, SERVER_PORT))

    # Invio dati in formato JSON
    messaggio = json.dumps(dati)
    client.sendall(messaggio.encode("utf-8"))

    # Ricezione risposta
    risposta = client.recv(4096).decode("utf-8")

    print("Risposta del server:")
    print(json.loads(risposta))

    client.close()

except ConnectionRefusedError:
    print("Errore di connessione al server")

except OSError as errore:
    print("Errore socket:", errore)

finally:
    try:
        client.close()
    except NameError:
        pass