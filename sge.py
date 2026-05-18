
# Sistema de Gestión de Estudiantes (SGE) básico
# Autor: Hader Alejandro Báez Méndez
# Materia: Algoritmos y programacion
# ============================================================

# Lista para almacenar los estudiantes
estudiantes = []

# Variable de conteo: lleva el total de estudiantes registrados
contadorEstudiantes = 0


# Función: mostrar un estudiante
def mostrarEstudiante(estudiante):
    print(f"  ID: {estudiante['id']}  |  "
          f"Nombre: {estudiante['nombre']} {estudiante['apellido']}  |  "
          f"Nota: {estudiante['nota']}")


# Función: Agregar estudiante
def agregarEstudiante():
    global contadorEstudiantes
    print("\n--- Agregar Estudiante ---")

    id_estudiante = input("  Ingrese el ID del estudiante : ")

    # Validación: el ID no puede estar vacío
    if id_estudiante.strip() == "":
        print("  Error: el ID no puede estar vacío.")
        return

    nombre   = input("  Ingrese el nombre            : ")
    apellido = input("  Ingrese el apellido          : ")

    # Validación y conversión de nota
    try:
        nota = float(input("  Ingrese la nota (0.0 - 5.0)  : "))
        if nota < 0.0 or nota > 5.0:
            print("  Error: la nota debe estar entre 0.0 y 5.0.")
            return
    except ValueError:
        print("  Error: ingrese un valor numérico para la nota.")
        return

    # Construcción del registro del estudiante
    estudiante = {
        "id"      : id_estudiante.strip(),
        "nombre"  : nombre.strip(),
        "apellido": apellido.strip(),
        "nota"    : nota
    }

    estudiantes.append(estudiante)
    contadorEstudiantes += 1  # incremento del contador

    print(f"\n  Estudiante agregado correctamente.")
    print(f"  Total de estudiantes registrados: {contadorEstudiantes}")


# Función: Mostrar todos los estudiantes
def mostrarEstudiantes():
    print("\n--- Lista de Estudiantes ---")

    # Verificación con variable de conteo
    if contadorEstudiantes == 0:
        print("  No hay estudiantes registrados.")
    else:
        # Iteración ascendente sobre la lista
        for i in range(contadorEstudiantes):
            print(f"  [{i + 1}]", end=" ")
            mostrarEstudiante(estudiantes[i])

    print(f"\n  Total: {contadorEstudiantes} estudiante(s)")


# Función: Buscar estudiante por ID
def buscarEstudiante():
    print("\n--- Buscar Estudiante por ID ---")
    id_buscar = input("  Ingrese el ID a buscar: ")

    encontrado = False  # variable bandera

    for estudiante in estudiantes:
        if estudiante["id"] == id_buscar.strip():
            print("\n  Estudiante encontrado:")
            mostrarEstudiante(estudiante)
            encontrado = True
            break  # se rompe al econtrar el registro

    # La bandera determina el mensaje de resultado
    if not encontrado:
        print(f"  No se encontró ningún estudiante con ID: {id_buscar}")


# Función: Mostrar menú principal
def mostrarMenu():
    print("\n" + "=" * 44)
    print("    Sistema de Gestión de Estudiantes")
    print("=" * 44)
    print("  1. Agregar estudiante")
    print("  2. Mostrar todos los estudiantes")
    print("  3. Buscar estudiante por ID")
    print("  4. Salir")
    print("=" * 44)


# Función principal
def main():
    banderaSalir = False  # bandera que controla el bucle principal

    print("\nBienvenido al Sistema de Gestión de Estudiantes (SGE)")

    # Estructura de repetición condicionada al comienzo (while)
    while not banderaSalir:
        mostrarMenu()
        opcion = input("  Seleccione una opción: ")

        # Estructura de decisión múltiple (if / elif)
        if opcion == "1":
            agregarEstudiante()
        elif opcion == "2":
            mostrarEstudiantes()
        elif opcion == "3":
            buscarEstudiante()
        elif opcion == "4":
            banderaSalir = True  # activa la bandera de salida
            print("\n  Gracias por usar el SGE. ¡Hasta pronto!")
        else:
            print("  Opción no válida. Seleccione entre 1 y 4.")


if __name__ == "__main__":
    main()
