"""
Tarea Semana 11 - Búsqueda y ordenación de elementos en arreglos multidimensionales
Programa que solicita 25 valores numéricos por consola, los almacena en una
matriz de 5x5 y luego los muestra organizados en filas y columnas.
"""


def pedir_valor(fila, columna):
    """Solicita un valor numérico válido al usuario para una posición dada."""
    while True:
        entrada = input(f"Ingrese el valor para la posición [{fila}][{columna}]: ")
        try:
            return int(entrada)
        except ValueError:
            print("Valor inválido. Por favor ingrese un número entero.")


def ingresar_matriz(filas, columnas):
    """Crea y llena una matriz de filas x columnas con datos ingresados por consola."""
    matriz = [[0 for _ in range(columnas)] for _ in range(filas)]

    for i in range(filas):
        for j in range(columnas):
            matriz[i][j] = pedir_valor(i, j)

    return matriz


def mostrar_matriz(matriz):
    """Muestra la matriz organizada en filas y columnas."""
    print("\nMatriz ingresada:")
    for fila in matriz:
        for valor in fila:
            print(valor, end="\t")
        print()


def main():
    FILAS = 5
    COLUMNAS = 5

    print("=== Ingreso de matriz 5x5 ===")
    matriz = ingresar_matriz(FILAS, COLUMNAS)
    mostrar_matriz(matriz)


if __name__ == "__main__":
    main()
