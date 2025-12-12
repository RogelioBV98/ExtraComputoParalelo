import numpy as np
import cupy as cp
import time

print(" ----------------------------------------")
print("PROBLEMA 3: Suma de elementos de vector grande")
print(" ----------------------------------------")

SIZE = 250_000_000
print(f"Tamaño del vector: {SIZE:,} elementos")

# CPU
print("\n[CPU] Generando vector...")
vector_cpu = np.random.rand(SIZE).astype(np.float32)

print("[CPU] Calculando suma...")
start_cpu = time.perf_counter()
suma_cpu = np.sum(vector_cpu)
end_cpu = time.perf_counter()
cpu_time = end_cpu - start_cpu

print(f"[CPU] Suma total: {suma_cpu}")
print(f"[CPU] Tiempo: {cpu_time:.4f} segundos ({cpu_time*1000:.2f} ms)")

# GPU
print("\n[GPU] Copiando datos a GPU...")
start_transfer = time.perf_counter()
vector_gpu = cp.asarray(vector_cpu)
cp.cuda.Stream.null.synchronize()
end_transfer = time.perf_counter()
transfer_time = end_transfer - start_transfer

print("[GPU] Calculando suma en GPU...")
start_gpu = time.perf_counter()
suma_gpu = cp.sum(vector_gpu)
cp.cuda.Stream.null.synchronize()
end_gpu = time.perf_counter()
gpu_compute_time = end_gpu - start_gpu

print("[GPU] Copiando resultado a CPU...")
start_transfer_back = time.perf_counter()
suma_resultado = suma_gpu.get()
end_transfer_back = time.perf_counter()
transfer_back_time = end_transfer_back - start_transfer_back

gpu_total_time = transfer_time + gpu_compute_time + transfer_back_time

print(f"\n[GPU] Suma total: {suma_resultado}")
print(f"[GPU] Tiempos:")
print(f"  - Transferencia CPU->GPU: {transfer_time:.4f} s ({transfer_time*1000:.2f} ms)")
print(f"  - Cálculo en GPU: {gpu_compute_time:.4f} s ({gpu_compute_time*1000:.2f} ms)")
print(f"  - Transferencia GPU->CPU: {transfer_back_time:.4f} s")
print(f"  - Tiempo total GPU: {gpu_total_time:.4f} s")

# COMPARACIÓN
print(" ----------------------------------------")
print("COMPARACIÓN CPU vs GPU")
print(" ----------------------------------------")
print(f"Tiempo CPU: {cpu_time*1000:.2f} ms")
print(f"Tiempo GPU (total): {gpu_total_time*1000:.2f} ms")
print(f"Tiempo GPU (solo cómputo): {gpu_compute_time*1000:.2f} ms")

speedup_total = cpu_time / gpu_total_time
speedup_compute = cpu_time / gpu_compute_time

print(f"\nAceleración (total): {speedup_total:.2f}x")
print(f"Aceleración (solo cómputo): {speedup_compute:.2f}x")

# Verificación
error_relativo = np.abs(suma_cpu - suma_resultado) / np.abs(suma_cpu)
print(f"\nError relativo: {error_relativo:.6e}")
