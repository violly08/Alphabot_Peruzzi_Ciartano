# server.py
import socket
from alphabot import AlphaBot

VELOCITA_MIN = 0
VELOCITA_MAX = 100
PASSO_VELOCITA = 10

bot = AlphaBot(speed=50)
velocita = 50
ultimo_movimento = "x"   # ultimo comando di movimento ricevuto

def imposta_velocita(nuova):
    """Aggiorna la velocità del robot. Adatta la chiamata all'API della tua libreria."""
    global velocita
    velocita = max(VELOCITA_MIN, min(VELOCITA_MAX, nuova))
    bot.set_speed(velocita)   # <-- cambia "set_speed" se la libreria usa un altro nome
    print(f"Velocità: {velocita}")

def muovi(cmd):
    """Esegue un movimento e lo ricorda, così può essere riapplicato dopo un cambio velocità."""
    global ultimo_movimento
    ultimo_movimento = cmd
    COMANDI[cmd]()

def aumenta():
    imposta_velocita(velocita + PASSO_VELOCITA)
    muovi(ultimo_movimento)   # riapplica il movimento corrente con la nuova velocità

def diminuisci():
    imposta_velocita(velocita - PASSO_VELOCITA)
    muovi(ultimo_movimento)

COMANDI = {
    "w": bot.forward,
    "s": bot.backward,
    "a": bot.left,
    "d": bot.right,
    "x": bot.stop,
}

SPECIALI = {
    "+": aumenta,
    "-": diminuisci,
}

HOST = "0.0.0.0"
PORT = 5000

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind((HOST, PORT))
srv.listen(1)
print(f"In ascolto sulla porta {PORT}...")

try:
    while True:
        conn, addr = srv.accept()
        print("Connesso:", addr)
        try:
            while True:
                data = conn.recv(64)
                if not data:              # client disconnesso
                    break
                for ch in data.decode(errors="ignore"):
                    if ch in COMANDI:
                        muovi(ch)
                    elif ch in SPECIALI:
                        SPECIALI[ch]()
        except ConnectionError:
            pass
        finally:
            ultimo_movimento = "x"
            bot.stop()                    # sicurezza: ferma il robot
            conn.close()
            print("Disconnesso")
except KeyboardInterrupt:
    pass
finally:
    bot.cleanup()
    srv.close()