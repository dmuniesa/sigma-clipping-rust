import numpy as np
import time
from sigma_clipping import sigma_clip
try:
    from astropy.stats import sigma_clip as astropy_sigma_clip
    ASTROPY_AVAILABLE = True
except ImportError:
    ASTROPY_AVAILABLE = False

def benchmark():
    # Parámetros
    size = 50_000_000
    sigma = 3.0
    iters = 5
    
    # Crear datos aleatorios con algunos outliers
    print(f"Generando {size:,} elementos...")
    data = np.random.normal(0, 1, size)
    data[np.random.choice(size, 1000)] = 100 # Inyectar outliers
    
    print("\n--- Benchmark: Rust Implementation ---")
    start = time.perf_counter()
    rust_result = sigma_clip(data, sigma=sigma, max_iter=iters)
    rust_time = time.perf_counter() - start
    print(f"Tiempo Rust: {rust_time:.4f} segundos")
    
    if ASTROPY_AVAILABLE:
        print("\n--- Benchmark: Astropy Implementation ---")
        # astropy devuelve un MaskedArray por defecto
        start = time.perf_counter()
        astropy_result = astropy_sigma_clip(data, sigma=sigma, maxiters=iters)
        astropy_time = time.perf_counter() - start
        print(f"Tiempo Astropy: {astropy_time:.4f} segundos")
        
        print(f"\nSpeedup: {astropy_time / rust_time:.2f}x más rápido")
    else:
        print("\nAstropy no está instalado en este entorno.")
        print("Para comparar, instala astropy con: pip install astropy")

if __name__ == "__main__":
    benchmark()
