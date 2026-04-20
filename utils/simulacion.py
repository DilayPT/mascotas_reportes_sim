import random
from datetime import datetime, timedelta

# ──────────────────────────────────────────────
# HU1 – Registro de usuarios
# TABLA: USUARIOS (id_usuario, nombre, correo, telefono, contraseña)
# ──────────────────────────────────────────────
def simular_usuarios(n=20):
    nombres = ["Carlos Pérez", "Ana Gómez", "Luis Martínez", "María López",
               "Jorge Rodríguez", "Sofía Hernández", "Andrés Torres", "Valentina Díaz",
               "Felipe Vargas", "Isabella Mora", "Samuel Castro", "Daniela Ríos"]
    dominios = ["gmail.com", "hotmail.com", "yahoo.com", "outlook.com"]

    simulaciones = []
    for i in range(n):
        nombre = random.choice(nombres)
        primer_nombre = nombre.split()[0].lower()
        correo = f"{primer_nombre}{random.randint(1, 99)}@{random.choice(dominios)}"
        telefono = f"3{random.randint(100000000, 199999999)}"
        contrasena = f"Pass{random.randint(1000, 9999)}!"

        simulaciones.append({
            "id_usuario": i + 1,
            "nombre": nombre,
            "correo": correo,
            "telefono": telefono,
            "contraseña": contrasena
        })

    return simulaciones


# ──────────────────────────────────────────────
# HU2 – Registro de mascotas
# TABLA: MASCOTAS (id_mascota, nombre, tipo, raza, descripcion, id_usuario)
# ──────────────────────────────────────────────
def simular_mascotas(n=20, ids_usuarios_validos=None):
    if ids_usuarios_validos is None:
        ids_usuarios_validos = list(range(1, 21))

    tipos_y_razas = {
        "perro":   ["labrador", "bulldog", "golden retriever", "poodle", "beagle"],
        "gato":    ["siamés", "persa", "bengalí", "mestizo", "angora"],
        "conejo":  ["angora", "enano", "belier", "rex"],
        "ave":     ["canario", "periquito", "loro", "cacatúa"]
    }
    nombres_mascotas = ["Max", "Luna", "Coco", "Milo", "Bella", "Rocky", "Nala", "Thor", "Kira", "Simba"]
    descripciones = [
        "Muy juguetón y amigable",
        "Tranquilo, le gusta dormir",
        "Activo y curioso",
        "Tímido pero cariñoso",
        "Le encanta salir a pasear",
        "Sociable con otros animales"
    ]

    simulaciones = []
    for i in range(n):
        tipo = random.choice(list(tipos_y_razas.keys()))

        simulaciones.append({
            "id_mascota": i + 1,
            "nombre": random.choice(nombres_mascotas),
            "tipo": tipo,
            "raza": random.choice(tipos_y_razas[tipo]),
            "descripcion": random.choice(descripciones),
            "id_usuario": random.choice(ids_usuarios_validos)
        })

    return simulaciones


# ──────────────────────────────────────────────
# HU3 – Creación de reportes
# TABLA: REPORTES (id_reporte, tipo_reporte, fecha, estado, id_usuario)
# ──────────────────────────────────────────────
def simular_reportes(n=20, ids_usuarios_validos=None):
    if ids_usuarios_validos is None:
        ids_usuarios_validos = list(range(1, 21))

    tipos_reporte = ["perdido", "encontrado"]
    fecha_inicio = datetime(2026, 1, 1)

    simulaciones = []
    for i in range(n):
        simulaciones.append({
            "id_reporte": i + 1,
            "tipo_reporte": random.choice(tipos_reporte),
            "fecha": fecha_inicio + timedelta(days=random.randint(0, 90)),
            "estado": "activo",
            "id_usuario": random.choice(ids_usuarios_validos)
        })

    return simulaciones


# ──────────────────────────────────────────────
# HU4 – Gestión de imágenes
# TABLA: IMAGENES (id_imagen, url_imagen, descripcion, id_reporte)
# ──────────────────────────────────────────────
def simular_imagenes(n=20, ids_reportes_validos=None):
    if ids_reportes_validos is None:
        ids_reportes_validos = list(range(1, 21))

    extensiones = [".jpg", ".png", ".jpeg", ".webp"]
    base_urls = [
        "https://mascotas.app/img/",
        "https://cdn.reportes.com/fotos/",
        "https://storage.mascotas.net/uploads/"
    ]
    descripciones = [
        "Foto de la mascota de frente",
        "Imagen tomada en el parque",
        "Foto enviada por el dueño",
        "Imagen del avistamiento",
        "Fotografía reciente de la mascota",
        "Captura del momento del encuentro"
    ]

    simulaciones = []
    for i in range(n):
        nombre_archivo = f"mascota_{random.randint(1000, 9999)}"
        url = random.choice(base_urls) + nombre_archivo + random.choice(extensiones)

        simulaciones.append({
            "id_imagen": i + 1,
            "url_imagen": url,
            "descripcion": random.choice(descripciones),
            "id_reporte": random.choice(ids_reportes_validos)
        })

    return simulaciones
