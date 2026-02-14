# utils.py

from datetime import datetime

def log(mensaje):
    with open("logs.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {mensaje}\n")


"""Solicita un número entero al usuario con validación"""
def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: Debe ingresar un número entero válido")

"""Solicita texto no vacío al usuario"""
def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Error: El campo no puede estar vacío")

"""Valida que un valor esté dentro de un rango"""
def validar_rango(valor, minimo, maximo):
    return minimo <= valor <= maximo