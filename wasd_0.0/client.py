# client.py
import socket
from pynput import keyboard

ALPHABOT_IP = "192.168.1.117"   # <-- metti l'IP del tuo AlphaBot
PORT = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
s.connect((ALPHABOT_IP, PORT))
print("Connesso. Usa W A S D (ESC per uscire)")

premuti = []          # tasti attualmente premuti, in ordine di pressione
ultimo_inviato = None

def aggiorna():
    """Invia al robot solo se il comando cambia."""
    global ultimo_inviato
    cmd = premuti[-1] if premuti else "x"   # vale l'ultimo tasto premuto
    if cmd != ultimo_inviato:
        s.sendall(cmd.encode())
        ultimo_inviato = cmd

def on_press(key):
    try:
        k = key.char.lower()
    except AttributeError:
        return
    if k in "wasd" and k not in premuti:    # ignora l'auto-repeat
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

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

s.sendall(b"x")
s.close()