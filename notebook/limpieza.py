import pandas as pd

# ──────────────────────────────────────────────
# HU1 – Normalización de USUARIOS
# ──────────────────────────────────────────────
def normalizar_usuarios(df):
    df = df.copy()
    df["id_usuario"] = df["id_usuario"].astype(int)
    df["nombre"]     = df["nombre"].astype("string").str.strip().str.title()
    df["correo"]     = df["correo"].astype("string").str.strip().str.lower()
    df["telefono"]   = df["telefono"].astype("string").str.strip()
    df["contraseña"] = df["contraseña"].astype("string").str.strip()
    return df


# ──────────────────────────────────────────────
# HU2 – Normalización de MASCOTAS
# ──────────────────────────────────────────────
def normalizar_mascotas(df):
    df = df.copy()
    df["id_mascota"] = df["id_mascota"].astype(int)
    df["id_usuario"] = df["id_usuario"].astype(int)
    df["nombre"]     = df["nombre"].astype("string").str.strip().str.title()
    df["tipo"]       = df["tipo"].astype("string").str.strip().str.lower()
    df["raza"]       = df["raza"].astype("string").str.strip().str.lower()
    df["descripcion"]= df["descripcion"].astype("string").str.strip()
    return df


# ──────────────────────────────────────────────
# HU3 – Normalización de REPORTES
# ──────────────────────────────────────────────
def normalizar_reportes(df):
    df = df.copy()
    df["id_reporte"]   = df["id_reporte"].astype(int)
    df["id_usuario"]   = df["id_usuario"].astype(int)
    df["tipo_reporte"] = df["tipo_reporte"].astype("string").str.strip().str.lower()
    df["estado"]       = df["estado"].astype("string").str.strip().str.lower()
    df["fecha"]        = pd.to_datetime(df["fecha"]).dt.strftime("%Y-%m-%d")
    return df


# ──────────────────────────────────────────────
# HU4 – Normalización de IMAGENES
# ──────────────────────────────────────────────
def normalizar_imagenes(df):
    df = df.copy()
    df["id_imagen"]  = df["id_imagen"].astype(int)
    df["id_reporte"] = df["id_reporte"].astype(int)
    df["url_imagen"] = df["url_imagen"].astype("string").str.strip()
    df["descripcion"]= df["descripcion"].astype("string").str.strip()
    return df
