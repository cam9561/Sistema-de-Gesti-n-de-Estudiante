# Readme.me
# Sistema de Gestión de Estudiantes

Sistema desarrollado en Python con SQLite3 para gestionar estudiantes y sus notas académicas, utilizando programación orientada a objetos y una base de datos relacional.

# Propósito
Aplicación de consola que permite registrar estudiantes y asignar calificaciones en distintas materias, integrando conceptos de POO, manejo de base de datos SQLite y validación de datos.

# Funcionalidades
- Agregar estudiantes (nombre, apellido y curso)
- Visualizar lista de estudiantes registrados
- Registrar notas por estudiante y materia
- Consultar notas de un estudiante
- Validación de datos de entrada
- Manejo de errores y excepciones
- Persistencia de datos con SQLite

# Estructura del Proyecto
proyecto_estudiantes
- main.py # Menú principal y flujo del programa
- modelo.py # Clase Estudiante (POO)
- database.py # Conexión y operaciones con SQLite (CRUD)
- utils.py # Funciones de validación y entrada de datos
- estudiantes.db # Base de datos SQLite
- README.md # Documentación del proyecto

# Sistema de Gestión de Estudiantes

Sistema desarrollado en Python con SQLite3 para gestionar estudiantes y sus notas académicas, utilizando programación orientada a objetos y una base de datos relacional.

# Propósito
Aplicación de consola que permite registrar estudiantes y asignar calificaciones en distintas materias, integrando conceptos de POO, manejo de base de datos SQLite y validación de datos.

# Funcionalidades
- Agregar estudiantes (nombre, apellido y curso)
- Visualizar lista de estudiantes registrados
- Registrar notas por estudiante y materia
- Consultar notas de un estudiante
- Validación de datos de entrada
- Manejo de errores y excepciones
- Persistencia de datos con SQLite

# Estructura del Proyecto
- Uso del Sistema
- Menú Principal

El sistema presenta un menú interactivo con las siguientes opciones:

- Agregar estudiante
Permite registrar un nuevo estudiante en la base de datos.

- Mostrar estudiantes
Lista todos los estudiantes almacenados.

- Asignar nota
Registra una calificación para un estudiante en una materia.

- Ver notas de un estudiante
Muestra las notas registradas para un estudiante específico.

- Salir
Finaliza la ejecución del sistema.

- Materias Precargadas

Matemática Discreta

Lógica de Programación

Base de Datos 1

- Base de Datos
- Tablas

Estudiantes: id, nombre, apellido, curso

Materias: id, nombre

Notas: id, estudiante_id, materia_id, nota, fecha

- Conceptos Aplicados

Programación Orientada a Objetos

Modularización del código

Manejo de excepciones

Base de datos SQLite

Validación de datos de usuario

- Autor

César Alarcón – Trabajo Práctico Integrador Final

- Licencia

Proyecto educativo – Uso académico