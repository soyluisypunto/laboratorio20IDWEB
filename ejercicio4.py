def normalizar(lista, modo):
    if modo not in ("minmax", "zscore", "unit"):
        raise ValueError("Modo inválido")

    datos = lista.copy()

    if modo == "minmax":
        minimo = min(datos)
        maximo = max(datos)
        rango = maximo - minimo
        if rango == 0:
            return [0 for _ in datos]
        return [(x - minimo) / rango for x in datos]

    if modo == "zscore":
        n = len(datos)
        media = sum(datos) / n
        var = sum((x - media) ** 2 for x in datos) / n
        desviacion = var ** 0.5
        if desviacion == 0:
            return [0 for _ in datos]
        return [(x - media) / desviacion for x in datos]

    if modo == "unit":
        norma = sum(x**2 for x in datos) ** 0.5
        if norma == 0:
            return [0 for _ in datos]
        return [x / norma for x in datos]

valores = [10, 20, 30]

print("MinMax:", normalizar(valores, "minmax"))
print("ZScore:", normalizar(valores, "zscore"))
print("Unit:", normalizar(valores, "unit"))
print("Original:", valores)