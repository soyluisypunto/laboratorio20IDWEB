def calcular_impuestos(ingreso_mensual):
    tramo1 = tramo2 = tramo3 = tramo4 = 0

    if ingreso_mensual < 0:
        print("Error: el ingreso mensual no puede ser negativo")
        return None

    if 0 <= ingreso_mensual <= 2000:
        tramo1 = 0
    elif 2000 < ingreso_mensual <= 5000:
        tramo2 = ingreso_mensual * 0.10
    elif 5000 < ingreso_mensual <= 10000:
        tramo3 = ingreso_mensual * 0.20
    elif ingreso_mensual > 10000:
        tramo4 = ingreso_mensual * 0.40

    tramos_total = tramo1 + tramo2 + tramo3 + tramo4
    tasa_efectiva = (tramos_total / ingreso_mensual) * 100

    print("Resultados")
    print(f"Tramo 1: {tramo1:.2f}")
    print(f"Tramo 2: {tramo2:.2f}")
    print(f"Tramo 3: {tramo3:.2f}")
    print(f"Tramo 4: {tramo4:.2f}")
    print(f"Total de impuestos: {tramos_total:.2f}")
    print(f"Tasa efectiva: {tasa_efectiva:.2f}%")

while True:
    ingreso = float(input("Ingrese su ingreso mensual (0 para salir): "))
    if ingreso == 0:
        break
    calcular_impuestos(ingreso)
