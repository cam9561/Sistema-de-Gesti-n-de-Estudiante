# main.py

from database import (
    crear_tablas,
    insertar_materias,
    agregar_estudiante,
    obtener_estudiantes,
    agregar_nota,
    obtener_notas_por_estudiante,
    actualizar_curso,
    eliminar_estudiante
)

from modelo import Estudiante

from utils import pedir_entero, pedir_texto

from utils import log

log("Sistema iniciado")
log("Estudiante agregado")


def mostrar_menu():
    print("\n=== SISTEMA DE ESTUDIANTES ===")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Asignar nota")
    print("4. Ver notas")
    print("5. Actualizar curso de estudiante")
    print("6. Eliminar estudiante")
    print("7. Salir")


def main():
    crear_tablas()
    insertar_materias()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            curso = input("Curso: ")

            agregar_estudiante(nombre, apellido, curso)
            print("Estudiante agregado correctamente")

        elif opcion == "2":
            datos = obtener_estudiantes()
            print("\n--- Lista de estudiantes ---")
            for fila in datos:
                estudiante = Estudiante(*fila)
                print(estudiante)

        elif opcion == "3":
            estudiante_id = pedir_entero("ID del estudiante: ")
            materia_id = pedir_entero("ID de la materia (1-3): ")
            nota = int(input("Nota: "))
            fecha = input("Fecha (YYYY-MM-DD): ")

            agregar_nota(estudiante_id, materia_id, nota, fecha)

        elif opcion == "4":
            estudiante_id = pedir_entero("ID del estudiante: ")
            notas = obtener_notas_por_estudiante(estudiante_id)

            if not notas:
                print("No hay notas registradas")
            else:
                print("\nNotas del estudiante:")
                for materia, nota, fecha in notas:
                    print(f"{materia}: {nota} ({fecha})")

        elif opcion == "5":
            estudiante_id = pedir_entero("ID del estudiante: ")
            nuevo_curso = pedir_texto("Nuevo curso: ")
            actualizar_curso(estudiante_id, nuevo_curso)
            print("Curso actualizado")

        elif opcion == "6":
            estudiante_id = pedir_entero("ID del estudiante a eliminar: ")
            eliminar_estudiante(estudiante_id)
            print("Estudiante eliminado")


        elif opcion == "5":
            print("Saliendo del sistema")
            break

        else:
            print("Opción inválida")


if __name__ == "__main__":
    main()

