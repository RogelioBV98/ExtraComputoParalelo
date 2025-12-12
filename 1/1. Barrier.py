import threading
import time
import random

jugadores = 5
barrier = threading.Barrier(jugadores)

def jugador(id_jugador):
    print(f"Jugador {id_jugador} prepara sus cartas")
    time.sleep(random.uniform(1, 3))
    print(f"Jugador {id_jugador} listo")
    barrier.wait()
    print(f"Jugador {id_jugador} juega su carta")

hilos = []
for i in range(jugadores):
    t = threading.Thread(target=jugador, args=(i,))
    t.start()
    hilos.append(t)

for t in hilos:
    t.join()
