import sys
import pandas as pd
import os

# Forzar UTF-8 en la terminal de Windows
sys.stdout.reconfigure(encoding="utf-8")

from utils.simulacion import (
    simular_usuarios,
    simular_mascotas,
    simular_reportes,
    simular_imagenes
)
from notebook.limpieza import (
    normalizar_usuarios,
    normalizar_mascotas,
    normalizar_reportes,
    normalizar_imagenes
)

# ── Crear directorios de salida ──────────────────────────────
os.makedirs("output/csv",  exist_ok=True)
os.makedirs("output/json", exist_ok=True)

# ── Paso 1: Simulación de datos ──────────────────────────────
print("=" * 55)
print("  SISTEMA DE SIMULACIÓN - MASCOTAS Y REPORTES")
print("=" * 55)
print("\n[1/3] Generando datos simulados...")

N_USUARIOS = 20
N_MASCOTAS = 30
N_REPORTES = 25
N_IMAGENES = 40

usuarios_raw = simular_usuarios(n=N_USUARIOS)

ids_usuarios = [u["id_usuario"] for u in usuarios_raw]

mascotas_raw = simular_mascotas(n=N_MASCOTAS, ids_usuarios_validos=ids_usuarios)
reportes_raw = simular_reportes(n=N_REPORTES, ids_usuarios_validos=ids_usuarios)

ids_reportes = [r["id_reporte"] for r in reportes_raw]

imagenes_raw = simular_imagenes(n=N_IMAGENES, ids_reportes_validos=ids_reportes)

# ── Paso 2: Crear DataFrames ─────────────────────────────────
df_usuarios = pd.DataFrame(usuarios_raw)
df_mascotas = pd.DataFrame(mascotas_raw)
df_reportes = pd.DataFrame(reportes_raw)
df_imagenes = pd.DataFrame(imagenes_raw)

# ── Paso 3: Normalización ─────────────────────────────────────
print("[2/3] Normalizando tipos y formato...")

df_usuarios = normalizar_usuarios(df_usuarios)
df_mascotas = normalizar_mascotas(df_mascotas)
df_reportes = normalizar_reportes(df_reportes)
df_imagenes = normalizar_imagenes(df_imagenes)

# ── Paso 4: Exportar CSV ──────────────────────────────────────
print("[3/3] Exportando archivos...")

df_usuarios.to_csv("output/csv/usuarios.csv", index=False, encoding="utf-8-sig")
df_mascotas.to_csv("output/csv/mascotas.csv", index=False, encoding="utf-8-sig")
df_reportes.to_csv("output/csv/reportes.csv", index=False, encoding="utf-8-sig")
df_imagenes.to_csv("output/csv/imagenes.csv", index=False, encoding="utf-8-sig")

# ── Exportar JSON ─────────────────────────────────────────────
df_usuarios.to_json("output/json/usuarios.json", orient="records", force_ascii=False, indent=2)
df_mascotas.to_json("output/json/mascotas.json", orient="records", force_ascii=False, indent=2)
df_reportes.to_json("output/json/reportes.json", orient="records", force_ascii=False, indent=2)
df_imagenes.to_json("output/json/imagenes.json", orient="records", force_ascii=False, indent=2)

# ── Resumen final ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("  SIMULACION COMPLETADA EXITOSAMENTE")
print("=" * 55)
print(f"  [OK] Usuarios  -> {len(df_usuarios):>3} registros")
print(f"  [OK] Mascotas  -> {len(df_mascotas):>3} registros")
print(f"  [OK] Reportes  -> {len(df_reportes):>3} registros")
print(f"  [OK] Imagenes  -> {len(df_imagenes):>3} registros")
print("\n  Archivos generados:")
print("  output/csv/   -> usuarios | mascotas | reportes | imagenes")
print("  output/json/  -> usuarios | mascotas | reportes | imagenes")

# ── Vista previa de los datos ─────────────────────────────────
sep = "-" * 55

print("\n" + sep)
print("  PREVIEW: USUARIOS")
print(sep)
print(df_usuarios.to_string(index=False))

print("\n" + sep)
print("  PREVIEW: MASCOTAS")
print(sep)
print(df_mascotas.to_string(index=False))

print("\n" + sep)
print("  PREVIEW: REPORTES")
print(sep)
print(df_reportes.to_string(index=False))

print("\n" + sep)
print("  PREVIEW: IMAGENES")
print(sep)
print(df_imagenes.to_string(index=False))
