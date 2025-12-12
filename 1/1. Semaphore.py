import threading
import time
import random

mesa = threading.Semaphore(1)

def jugador(nombre):
    for _ in range(3):
        mesa.acquire()
        print(f"{nombre} comienza a jugar")
        time.sleep(random.uniform(0.5, 1.5))
        print(f"{nombre} termina de jugar")
        mesa.release()
        time.sleep(0.5)

hilos = []
for nombre in ["Juan", "Maria", "Pedro", "Ana"]:
    t = threading.Thread(target=jugador, args=(nombre,))
    t.start()
    hilos.append(t)

for t in hilos:
    t.join()
