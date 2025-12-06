def get_n_from_user(prompt="Introduce un entero N (>= 3): "):
    while True:
        s = input(prompt)
        if not s or s.strip() == "":
            print("Entrada vacía. Intenta de nuevo.")
            continue
        try:
            n = int(s)
        except ValueError:
            print("No es un entero válido. Introduce un número entero como 3, 4, 5...")
            continue
        if n < 3:
            print("El número debe ser mayor o igual a 3. Intenta otra vez.")
            continue
        return n

def build_spiral(n):
    mat = [[0]*n for _ in range(n)]
    top, bottom = 0, n-1
    left, right = 0, n-1
    current = 1
    last = n * n

    while current <= last:
        for col in range(left, right+1):
            if current > last: break
            mat[top][col] = current
            current += 1
        top += 1

        for row in range(top, bottom+1):
            if current > last: break
            mat[row][right] = current
            current += 1
        right -= 1

        for col in range(right, left-1, -1):
            if current > last: break
            mat[bottom][col] = current
            current += 1
        bottom -= 1

        for row in range(bottom, top-1, -1):
            if current > last: break
            mat[row][left] = current
            current += 1
        left += 1

    return mat

def print_matrix(mat):
    if not mat:
        print("Matriz vacía.")
        return
    n = len(mat)
    width = len(str(n*n))
    for row in mat:
        print(" ".join(f"{x:>{width}d}" for x in row))

def main():
    try:
        n = get_n_from_user()
        spiral = build_spiral(n)
        print("\nMatriz espiral resultante:\n")
        print_matrix(spiral)
    except (KeyboardInterrupt, EOFError):
        print("\nEntrada interrumpida. Saliendo.")

if __name__ == "__main__":
    main()
