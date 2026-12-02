"""
test_storage.py - Pruebas prácticas de estrés para el módulo de persistencia.
"""
import os
from storage import cargar_notas, guardar_notas

ARCHIVO_TEST = "test_temporal.json"


def limpiar():
    if os.path.exists(ARCHIVO_TEST):
        os.remove(ARCHIVO_TEST)


print("--- INICIANDO PRUEBAS DE PERSISTENCIA ---")

# Caso 1: Archivo inexistente (debe retornar lista vacía sin caerse)
limpiar()
notas = cargar_notas(ARCHIVO_TEST)
print(f"Caso 1 (Archivo inexistente): Notas obtenidas = {notas} -> {'PASS' if notas == [] else 'FAIL'}")

# Caso 2: Guardar datos con acentos y eñes
datos_demo = [
    {
        "id": 1,
        "titulo": "Diseño y Programación",
        "contenido": "Atención a la sintaxis en español: á, é, í, ó, ú, ñ."
    }
]
guardado_ok = guardar_notas(datos_demo, ARCHIVO_TEST)
print(f"Caso 2 (Escritura UTF-8): Guardado exitoso -> {'PASS' if guardado_ok else 'FAIL'}")

# Caso 3: Leer el archivo recién guardado
notas_recuperadas = cargar_notas(ARCHIVO_TEST)
print(f"Caso 3 (Lectura fiel): Elementos recuperados = {len(notas_recuperadas)} -> {'PASS' if len(notas_recuperadas) == 1 else 'FAIL'}")

# Caso 4: Archivo corrupto (escribimos basura en el archivo para forzar JSONDecodeError)
with open(ARCHIVO_TEST, "w", encoding="utf-8") as f:
    f.write("{esto no es un json valido... [corrupcion")

notas_corruptas = cargar_notas(ARCHIVO_TEST)
print(f"Caso 4 (Manejo de archivo corrupto): Retorno seguro = {notas_corruptas} -> {'PASS' if notas_corruptas == [] else 'FAIL'}")

limpiar()
print("--- PRUEBAS FINALIZADAS ---")