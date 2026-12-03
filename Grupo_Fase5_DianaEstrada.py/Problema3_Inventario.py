# Función que aplica la lógica de negocio para calcular el reabastecimiento
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Procedimiento principal para recorrer la matriz y mostrar el informe
def main():
    # Matriz: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A001", "Cuaderno Argollado", 15, 30],
        ["A002", "Bolígrafo Negro", 50, 40],
        ["A003", "Resma Papel Carta", 10, 10],
        ["A004", "Carpeta Legajadora", 4, 20],
        ["A005", "Marcador Permanente", 12, 15]
    ]

    print("=== INFORME DE REABASTECIMIENTO ===\n")

    for fila in inventario:
        nombre_articulo = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Llamado a la función
        a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"Producto: {nombre_articulo:<22} -> Cantidad exacta a solicitar: {a_pedir}")

# Punto de entrada del programa
if __name__ == "__main__":
    main()