# Cómo incorporar Rust en tu librería de Python

La manera más sencilla y estándar hoy en día es utilizar **Maturin**. Aquí tienes la hoja de ruta para integrar este motor de Rust en un paquete de Python profesional.

## 1. Estructura del Proyecto Recomendada
Para una librería real, se suele separar el código Rust de los envoltorios (wrappers) de Python:

```text
mi-proyecto/
├── pyproject.toml      # Configuración de compilación (Maturin)
├── Cargo.toml          # Dependencias de Rust
├── src/                # Código fuente Rust
│   └── lib.rs
├── python/             # Código fuente Python (Opcional)
│   └── mi_libreria/
│       └── __init__.py
└── README.md
```

## 2. Configuración de `pyproject.toml`
Es el archivo más importante. Define que el proyecto se construye con Maturin:

```toml
[build-system]
requires = ["maturin>=1.0,<2.0"]
build-backend = "maturin"

[project]
name = "sigma_clipping"
version = "0.1.0"
description = "Algoritmo de sigma-clipping de alto rendimiento en Rust"
requires-python = ">=3.7"

[tool.maturin]
# Esto indica dónde está el código Rust si usas una carpeta mixta
features = ["pyo3/extension-module"]
```

## 3. Desarrollo Local
Para instalar tu librería en modo editable mientras programas:

```powershell
# Compila e instala el módulo en tu entorno actual
maturin develop --release
```

## 4. Distribución (Wheels)
Para que otros usen tu librería **sin instalar Rust**, debes empaquetarla:

1.  **Generar la "Wheel"**:
    ```powershell
    maturin build --release
    ```
    Esto creará un archivo `.whl` en `target/wheels/`.

2.  **Publicar en PyPI**:
    ```powershell
    maturin publish
    ```
    (Necesitarás una cuenta en PyPI).

## 5. Automatización (CI/CD)
Para no tener que compilar a mano para cada sistema operativo (Windows, Mac, Linux), se usa **GitHub Actions**.
El template oficial de [maturin-action](https://github.com/PyO3/maturin-action) se encarga de todo:
- Al crear una "Release" en GitHub.
- La acción compila para todos los sistemas.
- Sube los resultados directamente a PyPI.

## Resumen de ventajas
- **Velocidad nativa**: Obtienes el rendimiento de Rust (~4.4x vs Astropy).
- **Facilidad**: El usuario de Python no nota que hay Rust; solo hace `pip install`.
- **Seguridad de tipos**: Rust garantiza que no habrá errores de memoria (memoria segura).
