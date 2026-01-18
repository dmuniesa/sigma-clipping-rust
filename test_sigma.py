import numpy as np
try:
    from sigma_clipping import sigma_clip
    print("Módulo sigma_clipping cargado correctamente.")
except ImportError:
    print("El módulo sigma_clipping no está instalado.")
    print("Para usarlo, primero debes compilar el proyecto con 'maturin develop'.")
    exit(1)

# Crear datos con outliers
data = np.array([10, 12, 11, 13, 12, 100, 11, 12, -50, 10, 11])
print(f"Datos originales: {data}")

# Aplicar sigma-clipping
filtered_data = sigma_clip(data, sigma=2.0, max_iter=5)
print(f"Datos filtrados (sigma=2.0): {filtered_data}")

# Comparar con el original
print(f"Número de elementos originales: {len(data)}")
print(f"Número de elementos filtrados: {len(filtered_data)}")
