
from flask import Flask, request, jsonify
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Creazione database
def crea_database():
    conn = sqlite3.connect("utenti.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS utenti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()

# Registrazione utente
@app.route("/registrazione", methods=["POST"])
def registrazione():
    dati = request.json

    username = dati["username"]
    password = generate_password_hash(dati["password"])

    conn = sqlite3.connect("utenti.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO utenti (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        risposta = {"messaggio": "Registrazione riuscita"}
        codice = 201
    except sqlite3.IntegrityError:
        risposta = {"errore": "Username già esistente"}
        codice = 409

    conn.close()
    return jsonify(risposta), codice

# Login
@app.route("/login", methods=["POST"])
def login():
    dati = request.json

    username = dati["username"]
    password = dati["password"]

    conn = sqlite3.connect("utenti.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM utenti WHERE username = ?",
        (username,)
    )

    utente = cursor.fetchone()
    conn.close()

    if utente and check_password_hash(utente[0], password):
        return jsonify({"messaggio": "Login effettuato con successo"})

    return jsonify({"errore": "Credenziali errate"}), 401

if __name__ == "__main__":
    crea_database()
    app.run(host="0.0.0.0", port=5000)
