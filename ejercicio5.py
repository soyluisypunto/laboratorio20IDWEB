estudiantes = []

def agregar_estudiante():
    nombre = input("Nombre: ").strip()
    edad = int(input("Edad: "))
    promedio = float(input("Promedio: "))

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }

    estudiantes.append(estudiante)
    print("Estudiante agregado.\n")


def mostrar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados.\n")
        return
    
    for e in estudiantes:
        print(f"Nombre: {e['nombre']}, Edad: {e['edad']}, Promedio: {e['promedio']}")
    print()


def mejor_promedio():
    if not estudiantes:
        print("No hay estudiantes registrados.\n")
        return

    mejor = max(estudiantes, key=lambda x: x["promedio"])
    print("Mejor promedio:")
    print(f"Nombre: {mejor['nombre']} - {mejor['promedio']}\n")


def buscar_por_nombre():
    nombre = input("Ingrese el nombre a buscar: ").strip()
    encontrados = [e for e in estudiantes if e["nombre"].lower() == nombre.lower()]

    if encontrados:
        for e in encontrados:
            print(f"Nombre: {e['nombre']}, Edad: {e['edad']}, Promedio: {e['promedio']}")
    else:
        print("No se encontró el estudiante.")
    print()


def eliminar_por_nombre():
    nombre = input("Ingrese el nombre a eliminar: ").strip()
    global estudiantes

    antes = len(estudiantes)
    estudiantes = [e for e in estudiantes if e["nombre"].lower() != nombre.lower()]

    if len(estudiantes) < antes:
        print("Estudiante eliminado.\n")
    else:
        print("No se encontró ese nombre.\n")


# Menú principal
while True:
    print("----- MENÚ -----")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Mostrar estudiante con mejor promedio")
    print("4. Buscar por nombre")
    print("5. Eliminar por nombre")
    print("6. Salir")

    opcion = input("Seleccione opción: ")

    if opcion == "1":
        agregar_estudiante()
    elif opcion == "2":
        mostrar_estudiantes()
    elif opcion == "3":
        mejor_promedio()
    elif opcion == "4":
        buscar_por_nombre()
    elif opcion == "5":
        eliminar_por_nombre()
    elif opcion == "6":
        print("Saliendo...")
        break
    else:
        print("Opción inválida\n")
