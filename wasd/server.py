# server.py
import socket
from alphabot import AlphaBot

bot = AlphaBot(speed=50)

COMANDI = {
    "w": bot.forward,
    "s": bot.backward,
    "a": bot.left,
    "d": bot.right,
    "x": bot.stop,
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
                        COMANDI[ch]()
        except ConnectionError:
            pass
        finally:
            bot.stop()                    # sicurezza: ferma il robot
            conn.close()
            print("Disconnesso")
except KeyboardInterrupt:
    pass
finally:
    bot.cleanup()
    srv.close()