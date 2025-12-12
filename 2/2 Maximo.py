import numpy as np
import cupy as cp
import time

print(" ----------------------------------------")
print("PROBLEMA 2: Búsqueda de máximo en arreglo grande")
print(" ----------------------------------------")

N = 100_000_000
print(f"Tamaño del arreglo: {N:,} elementos")

# CPU 
print("\n[CPU] Generando arreglo...")
arr_cpu = np.random.rand(N).astype(np.float32)

print("[CPU] Buscando máximo...")
start_cpu = time.perf_counter()
max_cpu = np.max(arr_cpu)
end_cpu = time.perf_counter()
cpu_time = end_cpu - start_cpu

print(f"[CPU] Máximo encontrado: {max_cpu}")
print(f"[CPU] Tiempo: {cpu_time:.4f} segundos")

# GPU 
print("\n[GPU] Copiando datos a GPU...")
start_transfer = time.perf_counter()
arr_gpu = cp.array(arr_cpu)
cp.cuda.Stream.null.synchronize()
end_transfer = time.perf_counter()
transfer_time = end_transfer - start_transfer

print("[GPU] Buscando máximo en GPU...")
start_gpu = time.perf_counter()
max_gpu = cp.max(arr_gpu)
cp.cuda.Stream.null.synchronize()
end_gpu = time.perf_counter()
gpu_compute_time = end_gpu - start_gpu

print("[GPU] Copiando resultado a CPU...")
start_transfer_back = time.perf_counter()
max_gpu_host = max_gpu.get()
end_transfer_back = time.perf_counter()
transfer_back_time = end_transfer_back - start_transfer_back

gpu_total_time = transfer_time + gpu_compute_time + transfer_back_time

print(f"\n[GPU] Resultado: {max_gpu_host}")
print(f"[GPU] Tiempos:")
print(f"  - Transferencia CPU→GPU: {transfer_time:.4f} s")
print(f"  - Cálculo en GPU: {gpu_compute_time:.4f} s")
print(f"  - Transferencia GPU→CPU: {transfer_back_time:.4f} s")
print(f"  - Tiempo total GPU: {gpu_total_time:.4f} s")

# COMPARACIÓN
print(" ----------------------------------------")
print("COMPARACIÓN CPU vs GPU")
print(" ----------------------------------------")
print(f"Tiempo CPU: {cpu_time:.4f} segundos")
print(f"Tiempo GPU (total): {gpu_total_time:.4f} segundos")
print(f"Tiempo GPU (solo cómputo): {gpu_compute_time:.4f} segundos")

speedup_total = cpu_time / gpu_total_time
speedup_compute = cpu_time / gpu_compute_time

print(f"\nAceleración (total): {speedup_total:.2f}x")
print(f"Aceleración (solo cómputo): {speedup_compute:.2f}x")

# Verificación
print(f"\n¿Resultados iguales? {np.abs(max_cpu - max_gpu_host) < 1e-6}")
