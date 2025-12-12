import threading
import time
import random

SILLAS_ESPERA = 3
NUM_CLIENTES = 10
TIEMPO_CORTE = 2

# Semáforos y mutex
sillas_disponibles = threading.Semaphore(SILLAS_ESPERA)
barbero_disponible = threading.Semaphore(0)
corte_terminado = threading.Semaphore(0)
mutex = threading.Lock()

# Contadores
clientes_atendidos = 0
clientes_rechazados = 0
tienda_abierta = True

def barbero():
    global clientes_atendidos, tienda_abierta
    
    print("Barbero: Abriendo la barberia")
    
    while tienda_abierta or (clientes_atendidos + clientes_rechazados) < NUM_CLIENTES:
        print("Barbero: Esperando cliente...")
        
        # Esperar por cliente con timeout
        if barbero_disponible.acquire(timeout=1):
            # Atender cliente
            print("Barbero: Cortando cabello...")
            time.sleep(TIEMPO_CORTE)
            print("Barbero: Corte terminado")
            
            # Señalar al cliente que terminó
            corte_terminado.release()
            
            # Incrementar contador de atendidos
            with mutex:
                clientes_atendidos += 1
                print(f"Barbero: Cliente atendido ({clientes_atendidos} en total)")
        else:
            # Verificar si todos los clientes ya fueron procesados
            with mutex:
                total_procesados = clientes_atendidos + clientes_rechazados
                if total_procesados >= NUM_CLIENTES:
                    print("Barbero: Todos los clientes procesados")
                    break
    
    print("Barbero: Cerrando la barberia")

def cliente(id_cliente):
    global clientes_rechazados
    
    # Llegada aleatoria
    time.sleep(random.uniform(0.1, 1.5))
    
    print(f"Cliente {id_cliente}: Llega a la barberia")
    
    # Intentar sentarse
    if sillas_disponibles.acquire(blocking=False):
        print(f"Cliente {id_cliente}: Toma asiento en la sala de espera")
        
        # Despertar al barbero
        barbero_disponible.release()
        
        # Esperar su turno con el barbero
        print(f"Cliente {id_cliente}: Esperando turno...")
        corte_terminado.acquire()
        
        # Liberar silla
        sillas_disponibles.release()
        
        print(f"Cliente {id_cliente}: Sale satisfecho")
    else:
        # No hay sillas disponibles
        print(f"Cliente {id_cliente}: Sala de espera llena, se va")
        
        with mutex:
            clientes_rechazados += 1
            print(f"Cliente {id_cliente}: Rechazado ({clientes_rechazados} en total)")

# Iniciar barbero
barbero_hilo = threading.Thread(target=barbero)
barbero_hilo.start()

# Crear clientes
clientes_hilos = []
for i in range(NUM_CLIENTES):
    t = threading.Thread(target=cliente, args=(i,))
    clientes_hilos.append(t)
    t.start()
    time.sleep(random.uniform(0.1, 0.3))

# Esperar a que todos los clientes terminen
for t in clientes_hilos:
    t.join()

# Cerrar tienda
with mutex:
    tienda_abierta = False
    print("\n---------- No llegan mas clientes -------------")

# Esperar al barbero
barbero_hilo.join()

# Mostrar resumen final
print(" ----------------------------------------")
print("Resultados")
print(" ----------------------------------------")
print(f"Total de clientes que llegaron: {NUM_CLIENTES}")
print(f"Clientes atendidos satisfactoriamente: {clientes_atendidos}")
print(f"Clientes rechazados (sin espacio): {clientes_rechazados}")
print(f"Porcentaje de atención: {(clientes_atendidos/NUM_CLIENTES)*100:.1f}%")
print(f"Sillas en sala de espera: {SILLAS_ESPERA}")
print(" ----------------------------------------")
