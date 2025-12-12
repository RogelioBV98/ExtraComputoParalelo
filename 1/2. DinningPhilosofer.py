import threading
import time
import random

N = 5
tenedores = [threading.Semaphore(1) for _ in range(N)]
detener = False
comidas_por_filosofo = [0] * N
MAX_COMIDAS = 2
mutex = threading.Lock()

def filosofo(num):
    global detener
    
    while True:
        with mutex:
            if detener or comidas_por_filosofo[num] >= MAX_COMIDAS:
                break
        
        print(f"Filosofo {num} pensando...")
        time.sleep(random.uniform(1, 2))
        
        with mutex:
            if detener:
                break
        
        print(f"Filosofo {num} quiere comer")
        izq = num
        der = (num + 1) % N
        
        # Tomar tenedores con verificaciones intermedias
        if num == N - 1:
            tenedores[der].acquire()
            with mutex:
                if detener:
                    tenedores[der].release()
                    break
            tenedores[izq].acquire()
        else:
            tenedores[izq].acquire()
            with mutex:
                if detener:
                    tenedores[izq].release()
                    break
            tenedores[der].acquire()
        
        with mutex:
            if detener:
                tenedores[izq].release()
                tenedores[der].release()
                break
        
        print(f"Filosofo {num} comiendo...")
        time.sleep(random.uniform(1, 2))
        
        tenedores[izq].release()
        tenedores[der].release()
        
        with mutex:
            comidas_por_filosofo[num] += 1
            print(f"Filosofo {num} termino de comer ({comidas_por_filosofo[num]}/{MAX_COMIDAS})")
            
            todos_terminaron = all(c >= MAX_COMIDAS for c in comidas_por_filosofo)
            if todos_terminaron:
                detener = True
                print("---------- Todos los filisofos terminaron ------------")
                break

hilos = []
for i in range(N):
    hilo = threading.Thread(target=filosofo, args=(i,))
    hilo.start()
    hilos.append(hilo)

for h in hilos:
    h.join()

print("Simulacion de filosofos terminada")
print(f"Comidas por filosofo: {comidas_por_filosofo}")
