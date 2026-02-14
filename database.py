# database.py
import sqlite3

DB_NAME = "estudiantes.db"

def conectar():
    try:
        return sqlite3.connect(DB_NAME)
    except sqlite3.Error as e:
        print("Error al conectar con la base de datos:", e)
        return None

def crear_tablas():
    try:
        conexion = conectar()
        if conexion is None:
            return

        cursor = conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Estudiantes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                curso TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Materias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL UNIQUE
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Notas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                estudiante_id INTEGER,
                materia_id INTEGER,
                nota INTEGER,
                fecha TEXT,
                FOREIGN KEY (estudiante_id) REFERENCES Estudiantes(id),
                FOREIGN KEY (materia_id) REFERENCES Materias(id)
            )
        """)

        conexion.commit()
        conexion.close()
        print("Tablas creadas correctamente")

    except sqlite3.Error as e:
        print("Error al crear tablas:", e)

def agregar_estudiante(nombre, apellido, curso):
    try:
        conexion = conectar()
        if conexion is None:
            return

        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO Estudiantes (nombre, apellido, curso) VALUES (?, ?, ?)",
            (nombre, apellido, curso)
        )

        conexion.commit()
        conexion.close()
        print("Estudiante agregado")

    except sqlite3.Error as e:
        print("Error al agregar estudiante:", e)

def obtener_estudiantes():
    try:
        conexion = conectar()
        if conexion is None:
            return []

        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM Estudiantes")
        datos = cursor.fetchall()

        conexion.close()
        return datos

    except sqlite3.Error as e:
        print("Error al obtener estudiantes:", e)
        return []

def insertar_materias():
    try:
        conexion = conectar()
        if conexion is None:
            return

        cursor = conexion.cursor()

        materias = [
            ("Matemática Discreta",),
            ("Lógica de Programación",),
            ("Base de Datos 1",)
        ]

        for materia in materias:
            cursor.execute(
                "INSERT OR IGNORE INTO Materias (nombre) VALUES (?)",
                materia
            )

        conexion.close()
        print("Materias cargadas correctamente")

    except sqlite3.Error as e:
        print("Error al insertar materias:", e)
def agregar_nota(estudiante_id, materia_id, nota, fecha):
    try:
        conexion = conectar()
        if conexion is None:
            return

        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO Notas (estudiante_id, materia_id, nota, fecha)
            VALUES (?, ?, ?, ?)
        """, (estudiante_id, materia_id, nota, fecha))

        conexion.commit()
        conexion.close()
        print("Nota registrada correctamente")

    except sqlite3.Error as e:
        print("Error al registrar la nota:", e)


def obtener_notas_por_estudiante(estudiante_id):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT Materias.nombre, Notas.nota, Notas.fecha
            FROM Notas
            JOIN Materias ON Notas.materia_id = Materias.id
            WHERE Notas.estudiante_id = ?
        """, (estudiante_id,))

        datos = cursor.fetchall()
        conexion.close()
        return datos
        conexion.commit()
        conexion.close()

    except sqlite3.Error as e:
        print("Error al obtener notas:", e)
        return []

def eliminar_estudiante(estudiante_id):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Estudiantes WHERE id = ?", (estudiante_id,))
        conexion.commit()
        conexion.close()
    except sqlite3.Error as e:
        print("Error al eliminar:", e)

def actualizar_curso(estudiante_id, nuevo_curso):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE Estudiantes SET curso = ? WHERE id = ?",
            (nuevo_curso, estudiante_id)
        )
        conexion.commit()
        conexion.close()
    except sqlite3.Error as e:
        print("Error al actualizar:", e)
