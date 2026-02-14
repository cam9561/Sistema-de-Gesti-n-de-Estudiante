
# modelo.py

class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Estudiante(Persona):
    def __init__(self, id, nombre, apellido, curso):
        super().__init__(nombre, apellido)
        self.id = id
        self.curso = curso

    def __str__(self):
        return f"[ID {self.id}] {self.nombre} {self.apellido} - Curso {self.curso}"


