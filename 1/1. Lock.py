import threading
import time

archivo_lock = threading.Lock()
log_archivo = "registro.txt"

def escribir_log(mensaje, hilo_id):
    with archivo_lock:
        with open(log_archivo, "a") as f:
            f.write(f"Hilo {hilo_id}: {mensaje}\n")
        print(f"Hilo {hilo_id} escribio: {mensaje}")

def tarea_log(id_hilo):
    for i in range(3):
        escribir_log(f"Mensaje {i}", id_hilo)
        time.sleep(0.1)

hilos = []
for i in range(3):
    t = threading.Thread(target=tarea_log, args=(i,))
    t.start()
    hilos.append(t)

for t in hilos:
    t.join()
