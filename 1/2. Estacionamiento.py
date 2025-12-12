import threading
import time
import random

CAPACIDAD = 3
NUM_AUTOS = 5
estacionamiento = threading.Semaphore(CAPACIDAD)

def auto(id_auto):
    print(f"Auto {id_auto}: Buscando estacionamiento")
    
    if estacionamiento.acquire(timeout=2):
        print(f"Auto {id_auto}: Estacionado (lugares: {estacionamiento._value})")
        tiempo = random.uniform(3, 8)
        time.sleep(tiempo)
        print(f"Auto {id_auto}: Saliendo despues de {tiempo:.1f}s")
        estacionamiento.release()
    else:
        print(f"Auto {id_auto}: No encontro lugar, se va")

autos = []
for i in range(NUM_AUTOS):
    t = threading.Thread(target=auto, args=(i,))
    autos.append(t)
    t.start()
    time.sleep(random.uniform(0.2, 1))

for t in autos:
    t.join()

print("Estacionamiento cerrado")
