"""
storage.py - Módulo de persistencia defensiva en formato JSON.
Responsable de la carga, guardado y validación de notas.
"""
import json
import os

ARCHIVO_NOTAS_DEFAULT = "notas.json"


def cargar_notas(ruta_archivo: str = ARCHIVO_NOTAS_DEFAULT) -> list:
    """
    Carga la lista de notas desde un archivo JSON.
    Si el archivo no existe o está corrupto, retorna una lista vacía de forma segura.
    """
    if not os.path.exists(ruta_archivo):
        return []

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
            # Validación de tipo: nos aseguramos de que los datos sean una lista
            if isinstance(datos, list):
                return datos
            return []
    except (json.JSONDecodeError, UnicodeDecodeError):
        # El archivo está corrupto o vacío; no detenemos el programa
        print(f"[ALERTA] Archivo corrupto detectado en '{ruta_archivo}'. Inicializando lista limpia.")
        return []
    except Exception as e:
        print(f"[ERROR INESPERADO] Error al leer '{ruta_archivo}': {e}")
        return []


def guardar_notas(notas: list, ruta_archivo: str = ARCHIVO_NOTAS_DEFAULT) -> bool:
    """
    Guarda la lista de notas en el archivo JSON con indentación y UTF-8.
    Retorna True si la operación fue exitosa, False en caso de error.
    """
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as f:
            json.dump(notas, f, ensure_ascii=False, indent=4)
        return True
    except Exception as e:
        print(f"[ERROR] No se pudo guardar en '{ruta_archivo}': {e}")
        return False