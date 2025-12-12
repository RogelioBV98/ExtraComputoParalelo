import time
import numpy as np
import cupy as cp

# Configuración del tamaño de la matriz
N = 10000

print(" ----------------------------------------")
print(f"PROBLEMA 1: Multiplicación de matrices {N}x{N}")
print(" ----------------------------------------")


# CPU
print("\n[CPU] Generando matrices...")
A_cpu = np.random.rand(N, N).astype(np.float32)
B_cpu = np.random.rand(N, N).astype(np.float32)

print("[CPU] Calculando multiplicación...")
start_cpu = time.perf_counter()
C_cpu = A_cpu @ B_cpu
end_cpu = time.perf_counter()
cpu_time = end_cpu - start_cpu

print(f"[CPU] Tiempo total: {cpu_time:.3f} segundos")


# GPU
print("\n[GPU] Copiando matrices a GPU...")
start_transfer = time.perf_counter()
A_gpu = cp.asarray(A_cpu)
B_gpu = cp.asarray(B_cpu)
cp.cuda.Stream.null.synchronize()
end_transfer = time.perf_counter()
transfer_time = end_transfer - start_transfer

print("[GPU] Calculando multiplicación en GPU...")
start_gpu = time.perf_counter()
C_gpu = A_gpu @ B_gpu
cp.cuda.Stream.null.synchronize()
end_gpu = time.perf_counter()
gpu_compute_time = end_gpu - start_gpu

# Transferir resultado de vuelta
start_transfer_back = time.perf_counter()
C_gpu_host = C_gpu.get()
end_transfer_back = time.perf_counter()
transfer_back_time = end_transfer_back - start_transfer_back

gpu_total_time = transfer_time + gpu_compute_time + transfer_back_time

print(f"[GPU] Tiempos:")
print(f"  - Transferencia CPU->GPU: {transfer_time:.3f} s")
print(f"  - Cálculo en GPU: {gpu_compute_time:.3f} s")
print(f"  - Transferencia GPU->CPU: {transfer_back_time:.3f} s")
print(f"  - Tiempo total GPU: {gpu_total_time:.3f} s")


# COMPARACIÓN
print(" ----------------------------------------")
print("COMPARACION CPU vs GPU")
print(" ----------------------------------------")
print(f"Tiempo CPU: {cpu_time:.3f} segundos")
print(f"Tiempo GPU (total): {gpu_total_time:.3f} segundos")
print(f"Tiempo GPU (solo cómputo): {gpu_compute_time:.3f} segundos")

speedup_total = cpu_time / gpu_total_time
speedup_compute = cpu_time / gpu_compute_time

print(f"\nAceleracion (total): {speedup_total:.2f}x")
print(f"Aceleración (solo cómputo): {speedup_compute:.2f}x")

# Verificación de resultados
error = np.abs(C_cpu - C_gpu_host).max()
print(f"\nError máximo entre CPU y GPU: {error:.6f}")
