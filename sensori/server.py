import socket
import select
import time
from gpiozero import DistanceSensor
from alphaBot import AlphaBot

IP = "0.0.0.0"
PORT = 5000
SOGLIA = 20

robot = AlphaBot()

sensore = DistanceSensor(
    echo=18,
    trigger=17,
    max_distance=4
)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((IP, PORT))
server.listen(1)

print("Server AlphaBot in ascolto...")

while True:
    conn, addr = server.accept()
    print("Client connesso:", addr)

    comando = "x"
    buffer = ""
    ostacolo = False
    ultimo_avviso = None

    try:
        while True:

            # Ricezione comandi dal PC
            leggibile, _, _ = select.select([conn], [], [], 0.05)

            if leggibile:
                dati = conn.recv(1024).decode("utf-8")

                if not dati:
                    break

                buffer += dati

                while "\n" in buffer:
                    comando, buffer = buffer.split("\n", 1)

            # Lettura sensore
            distanza = sensore.distance * 100

            # Controllo ostacolo
            if distanza < SOGLIA:

                if not ostacolo:
                    print("OSTACOLO RILEVATO!")
                    conn.sendall(b"OSTACOLO RILEVATO! Robot fermo.\n")

                ostacolo = True
                robot.stop()

            else:

                if ostacolo:
                    print("Percorso libero!")
                    conn.sendall(b"Percorso libero!\n")

                ostacolo = False

            # Movimento solo se non ci sono ostacoli
            if not ostacolo:

                if comando == "w":
                    robot.forward()

                elif comando == "s":
                    robot.backward()

                elif comando == "a":
                    robot.left()

                elif comando == "d":
                    robot.right()

                else:
                    robot.stop()

    except (OSError, ValueError):
        print("Errore di comunicazione")

    finally:
        robot.stop()
        conn.close()