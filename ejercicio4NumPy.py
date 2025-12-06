import numpy as np

def normalizar_np(lista, modo):
    if modo not in ("minmax", "zscore", "unit"):
        raise ValueError("Modo inválido")

    arr = np.array(lista, dtype=float)

    if modo == "minmax":
        minimo = arr.min()
        maximo = arr.max()
        rango = maximo - minimo
        if rango == 0:
            return np.zeros_like(arr)
        return (arr - minimo) / rango

    if modo == "zscore":
        media = arr.mean()
        desviacion = arr.std()
        if desviacion == 0:
            return np.zeros_like(arr)
        return (arr - media) / desviacion

    if modo == "unit":
        norma = np.linalg.norm(arr)
        if norma == 0:
            return np.zeros_like(arr)
        return arr / norma
    
valores = [10, 20, 30]

print("MinMax (NumPy):", normalizar_np(valores, "minmax"))
print("ZScore (NumPy):", normalizar_np(valores, "zscore"))
print("Unit (NumPy):", normalizar_np(valores, "unit"))
print("Original:", valores)