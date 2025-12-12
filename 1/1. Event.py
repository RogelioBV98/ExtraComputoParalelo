import threading
import time

testigo = threading.Event()

def corredor(numero):
    print(f"Corredor {numero} listo")
    testigo.wait()
    print(f"Corredor {numero} comienza a correr")
    time.sleep(1)
    print(f"Corredor {numero} termina")

hilos = []
for i in range(4):
    t = threading.Thread(target=corredor, args=(i,))
    t.start()
    hilos.append(t)

time.sleep(2)
print("¡Comienza la carrera!")
testigo.set()

for t in hilos:
    t.join()
