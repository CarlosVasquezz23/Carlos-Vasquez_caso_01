from modelo.estudiante import Estudiante
from modelo.asignatura import Asignatura
from modelo.nota import Nota

class RegistroNotas:
    def __init__(self):
        self._estudiantes = []
        self._asignaturas = []
        self._notas = []

    def agregar_estudiante(self, matricula, nombre):
        self._estudiantes.append(Estudiante(matricula, nombre))

    def agregar_asignatura(self, codigo, nombre):
        self._asignaturas.append(Asignatura(codigo, nombre))

    def registrar_nota(self, matricula, codigo_asignatura, calificacion):
        estudiante = next((e for e in self._estudiantes if e.matricula == matricula), None)
        asignatura = next((a for a in self._asignaturas if a.codigo == codigo_asignatura), None)

        if estudiante and asignatura:
            self._notas.append(Nota(estudiante, asignatura, calificacion))

    def promedio_estudiante(self, matricula):
        notas_alumno = [n.calificacion for n in self._notas if n.estudiante.matricula == matricula]
        return sum(notas_alumno) / len(notas_alumno) if notas_alumno else 0.0

    def obtener_notas_estudiante(self, matricula):
        return [n for n in self._notas if n.estudiante.matricula == matricula]