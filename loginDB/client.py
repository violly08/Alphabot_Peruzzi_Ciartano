
import requests

SERVER = "http://127.0.0.1:5000"

print("1 - Registrazione")
print("2 - Login")

scelta = input("Scegli un'opzione: ")

username = input("Username: ")
password = input("Password: ")

if scelta == "1":
    url = SERVER + "/registrazione"
elif scelta == "2":
    url = SERVER + "/login"
else:
    print("Scelta non valida")
    exit()

dati = {
    "username": username,
    "password": password
}

try:
    risposta = requests.post(url, json=dati)

    print("Risposta del server:")
    print(risposta.json())

except requests.exceptions.RequestException:
    print("Errore di connessione al server")
