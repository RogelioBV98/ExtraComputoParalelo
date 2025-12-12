import threading
import queue
import time

cola_autos = queue.Queue()
lavado_completado = queue.Queue()

def lavador():
    while True:
        try:
            auto = cola_autos.get(timeout=3)
            print(f"Lavando auto {auto}")
            time.sleep(2)
            print(f"Auto {auto} lavado")
            lavado_completado.put(auto)
            cola_autos.task_done()
        except queue.Empty:
            break

def cliente(num_auto):
    print(f"Auto {num_auto} llega al lavado")
    cola_autos.put(num_auto)

for i in range(4):
    t = threading.Thread(target=cliente, args=(i,))
    t.start()
    time.sleep(0.5)

lavadores = []
for i in range(2):
    t = threading.Thread(target=lavador)
    t.start()
    lavadores.append(t)

cola_autos.join()
for t in lavadores:
    t.join()
