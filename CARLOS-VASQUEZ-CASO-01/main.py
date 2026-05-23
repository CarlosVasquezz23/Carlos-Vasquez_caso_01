from modelo.registro_notas import RegistroNotas


def main():
    sistema = RegistroNotas()

    sistema.agregar_estudiante("2024001", "Ana Pérez")
    sistema.agregar_estudiante("2024002", "Luis Gómez")

    sistema.agregar_asignatura("POO-01", "Programación Orientada a Objetos")
    sistema.agregar_asignatura("DB-01", "Bases de Datos")

    sistema.registrar_nota("2024001", "POO-01", 9.5)
    sistema.registrar_nota("2024001", "DB-01", 8.5)
    sistema.registrar_nota("2024002", "POO-01", 10.0)

    matricula_buscada = "2024001"
    promedio = sistema.promedio_estudiante(matricula_buscada)

    print(f"Estudiante: {matricula_buscada}")
    print(f"Promedio: {promedio}")


if __name__ == "__main__":
    main()