import socket
import threading
from pynput import keyboard

ALPHABOT_IP = "192.168.0.173"
PORT = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((ALPHABOT_IP, PORT))

print("Connesso all'AlphaBot!")
print("Usa W A S D per muoverti (ESC per uscire)")

premuti = []
ultimo_inviato = None
lock = threading.Lock()

def invia(cmd):
    try:
        with lock:
            s.sendall((cmd + "\n").encode())
    except OSError:
        pass

# Ricezione avvisi dal sensore
def ricevi():
    buffer = ""

    while True:
        try:
            dati = s.recv(1024).decode("utf-8")

            if not dati:
                break

            buffer += dati

            while "\n" in buffer:
                messaggio, buffer = buffer.split("\n", 1)
                print("\n" + messaggio)

        except OSError:
            break

thread = threading.Thread(target=ricevi, daemon=True)
thread.start()

def aggiorna():
    global ultimo_inviato

    cmd = premuti[-1] if premuti else "x"

    if cmd != ultimo_inviato:
        invia(cmd)
        ultimo_inviato = cmd

def on_press(key):
    try:
        k = key.char.lower()
    except AttributeError:
        return

    if k in "wasd" and k not in premuti:
        premuti.append(k)
        aggiorna()

def on_release(key):
    if key == keyboard.Key.esc:
        return False

    try:
        k = key.char.lower()
    except AttributeError:
        return

    if k in premuti:
        premuti.remove(k)
        aggiorna()

try:
    with keyboard.Listener(
        on_press=on_press,
        on_release=on_release
    ) as listener:
        listener.join()

finally:
    invia("x")
    s.close()
    print("Connessione chiusa")