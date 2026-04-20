# Mascotas Reportes — Simulación de Datos

Sistema de simulación de datos sintéticos para el proyecto **Mascotas Reportes**.  
Genera, normaliza y exporta datos para las 4 tablas principales del sistema.

---

## 📁 Estructura del proyecto

```
mascotas_reportes_sim/
├── main.py                  # Punto de entrada principal
├── requirements.txt         # Dependencias
├── README.md
├── utils/
│   └── simulacion.py        # Generadores de datos por tabla (HU1–HU4)
├── notebook/
│   └── limpieza.py          # Normalización de tipos y formato
└── output/
    ├── csv/                 # Archivos CSV exportados
    │   ├── usuarios.csv
    │   ├── mascotas.csv
    │   ├── reportes.csv
    │   └── imagenes.csv
    └── json/                # Archivos JSON exportados
        ├── usuarios.json
        ├── mascotas.json
        ├── reportes.json
        └── imagenes.json
```

---

## 🗄️ Tablas simuladas

| Tabla | Columnas | HU |
|---|---|---|
| `USUARIOS` | id_usuario, nombre, correo, telefono, contraseña | HU1 |
| `MASCOTAS` | id_mascota, nombre, tipo, raza, descripcion, id_usuario | HU2 |
| `REPORTES` | id_reporte, tipo_reporte, fecha, estado, id_usuario | HU3 |
| `IMAGENES` | id_imagen, url_imagen, descripcion, id_reporte | HU4 |

---

## ▶️ Cómo ejecutar

### Paso 1 — Crear el entorno virtual

```bash
python -m venv .venv
```

### Paso 2 — Activar el entorno virtual

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

Una vez activado, verás `(.venv)` al inicio de tu terminal.

### Paso 3 — Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 4 — Ejecutar la simulación

```bash
python main.py
```

Los archivos se generan automáticamente en `output/csv/` y `output/json/`.

### Paso 5 — Desactivar el entorno (opcional)

```bash
deactivate
```

> **En VS Code:** abre la paleta de comandos (`Ctrl+Shift+P`) → `Python: Select Interpreter` → selecciona `.venv\Scripts\python.exe` para que el editor use el entorno del proyecto.

---

## 📋 Historias de usuario

- **HU1** — Registro de usuarios: genera 20 usuarios con correo y contraseña válidos.
- **HU2** — Registro de mascotas: genera 30 mascotas con tipo/raza coherentes y FK de usuario.
- **HU3** — Creación de reportes: genera 25 reportes `perdido/encontrado` con estado `activo`.
- **HU4** — Gestión de imágenes: genera 40 imágenes con URLs válidas y FK de reporte.
