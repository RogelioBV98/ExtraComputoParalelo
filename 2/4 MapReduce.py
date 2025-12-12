import time
import numpy as np
import cupy as cp

print(" ----------------------------------------")
print("PROBLEMA 4: Map-Reduce con GPU")
print(" ----------------------------------------")

# Parámetros
N = 50_000_000
K = 1024
rng = np.random.default_rng(12345)
values_cpu = (rng.random(N).astype(np.float32) * 1e6)

print(f"Datos generados: {N:,} elementos, {K} buckets")

# CPU 
print("\n[CPU] Ejecutando Map-Reduce...")
start_cpu_total = time.perf_counter()

# Map
start_map = time.perf_counter()
keys = (values_cpu.astype(np.int64) % K)
end_map = time.perf_counter()
map_time = end_map - start_map

# Reduce
start_reduce = time.perf_counter()
counts_cpu = np.bincount(keys, minlength=K)
sums_cpu = np.bincount(keys, weights=values_cpu, minlength=K)
end_reduce = time.perf_counter()
reduce_time = end_reduce - start_reduce

end_cpu_total = time.perf_counter()
cpu_total_time = end_cpu_total - start_cpu_total

print(f"[CPU] Tiempos:")
print(f"  - Map: {map_time:.4f} s")
print(f"  - Reduce: {reduce_time:.4f} s")
print(f"  - Total: {cpu_total_time:.4f} s")

# GPU 
print("\n[GPU] Ejecutando Map-Reduce...")
start_gpu_total = time.perf_counter()

# Transferencia H2D
start_h2d = time.perf_counter()
arr_gpu = cp.array(values_cpu)
cp.cuda.Stream.null.synchronize()
end_h2d = time.perf_counter()
h2d_time = end_h2d - start_h2d

# Map en GPU
start_map_gpu = time.perf_counter()
keys_gpu = (arr_gpu.astype(cp.int64) % K)
cp.cuda.Stream.null.synchronize()
end_map_gpu = time.perf_counter()
map_gpu_time = end_map_gpu - start_map_gpu

# Reduce en GPU
start_reduce_gpu = time.perf_counter()
counts_gpu = cp.bincount(keys_gpu, minlength=K)
sums_gpu = cp.bincount(keys_gpu, weights=arr_gpu, minlength=K)
cp.cuda.Stream.null.synchronize()
end_reduce_gpu = time.perf_counter()
reduce_gpu_time = end_reduce_gpu - start_reduce_gpu

# Transferencia D2H
start_d2h = time.perf_counter()
counts_gpu_host = counts_gpu.get()
sums_gpu_host = sums_gpu.get()
end_d2h = time.perf_counter()
d2h_time = end_d2h - start_d2h

end_gpu_total = time.perf_counter()
gpu_total_time = end_gpu_total - start_gpu_total

print(f"\n[GPU] Tiempos:")
print(f"  - Transferencia H2D: {h2d_time:.4f} s")
print(f"  - Map: {map_gpu_time:.4f} s")
print(f"  - Reduce: {reduce_gpu_time:.4f} s")
print(f"  - Transferencia D2H: {d2h_time:.4f} s")
print(f"  - Total GPU: {gpu_total_time:.4f} s")

# COMPARACIÓN 
print(" ----------------------------------------")
print("COMPARACIÓN CPU vs GPU")
print(" ----------------------------------------")
print(f"Tiempo CPU total: {cpu_total_time:.4f} s")
print(f"Tiempo GPU total: {gpu_total_time:.4f} s")
print(f"Tiempo GPU (sin transferencias): {map_gpu_time + reduce_gpu_time:.4f} s")

speedup_total = cpu_total_time / gpu_total_time
speedup_compute = cpu_total_time / (map_gpu_time + reduce_gpu_time)

print(f"\nAceleración (total): {speedup_total:.2f}x")
print(f"Aceleración (solo cómputo): {speedup_compute:.2f}x")

# Verificación
counts_equal = np.array_equal(counts_cpu, counts_gpu_host)
sums_close = np.allclose(sums_cpu, sums_gpu_host, rtol=1e-6, atol=1e-3)
print(f"\nVerificación:")
print(f"  - Counts iguales: {counts_equal}")
print(f"  - Sums cercanas: {sums_close}")
