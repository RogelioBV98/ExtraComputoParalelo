import threading
import time

horno = threading.Condition()
pan_listo = False

def panadero():
    global pan_listo
    time.sleep(2)
    with horno:
        print("Panadero: Pan listo!")
        pan_listo = True
        horno.notify_all()

def cliente(num):
    with horno:
        while not pan_listo:
            print(f"Cliente {num}: Esperando pan...")
            horno.wait()
        print(f"Cliente {num}: Comprando pan")

panadero_hilo = threading.Thread(target=panadero)
clientes = [threading.Thread(target=cliente, args=(i,)) for i in range(3)]

panadero_hilo.start()
for c in clientes:
    c.start()

panadero_hilo.join()
for c in clientes:
    c.join()
