# Sigma-Clipping en Rust para Python

Este proyecto implementa un algoritmo de sigma-clipping altamente eficiente en Rust y lo expone como un módulo de Python.

## Pasos realizados para la configuración

Para que este proyecto funcione en tu entorno Windows con Conda y Rust, se han seguido estos pasos técnicos:

### 1. Preparación del Entorno
Se ha verificado la existencia de las herramientas necesarias:
- **Rust/Cargo**: Instalado en `C:\Users\djmun\.cargo\bin`.
- **Python/Conda**: Entorno `strava` en `C:\Users\djmun\miniconda3\envs\strava`.
- **Maturin**: Instalado dentro del entorno conda para gestionar el puente Rust-Python.

### 2. Configuración de Archivos
- `Cargo.toml`: Define el crate como `cdylib` y añade `pyo3` y `numpy`.
- `pyproject.toml`: Configurado con `version = "0.1.0"` (obligatorio para versiones modernas de maturin) y el backend de construcción.
- `src/lib.rs`: Implementación iterativa del sigma-clipping usando `ndarray`.

### 3. Comandos de Compilación (Ejecutados/Recomendados)

Desde la terminal de PowerShell, para compilar e instalar en tu entorno `strava`:

```powershell
# 1. Asegurarse de que las herramientas están en el PATH (si no se han cargado automáticamente)
$env:PATH = "C:\Users\djmun\.cargo\bin;" + $env:PATH

# 2. Compilar e instalar el módulo localmente usando maturin
# (Maturin detecta el entorno conda activo 'strava' automáticamente)
maturin develop
```

### 4. Ejecución del Test
Una vez instalado, el módulo se puede usar como cualquier otra librería de Python:

```powershell
python test_sigma.py
```

## Ejemplo de Uso en Python

```python
import numpy as np
from sigma_clipping import sigma_clip

# Datos con ruido
data = np.array([10, 12, 11, 100, 12, 11, -50])

# Filtrado (por defecto sigma=3.0, iter=5)
filtered = sigma_clip(data, sigma=2.0)

print(filtered)
# Salida: [10, 12, 11, 12, 11]
```

## Solución de Errores Comunes
- **"project.version field is required"**: Se solucionó añadiendo la versión explícita en `pyproject.toml`.
- **"maturin failed ... valid version"**: Sincronización entre `Cargo.toml` y `pyproject.toml`.
- **"No se reconoce 'cargo'"**: Se soluciona inyectando el path de `.cargo/bin` en la sesión actual.
