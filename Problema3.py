def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    Si el stock actual es menor al mínimo, retorna la diferencia;
    de lo contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario e imprime el nombre del artículo
    junto con la cantidad que debe ser solicitada.
    """
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    print(f"{'Artículo':<25} | {'Cantidad a pedir':<18}")
    print("-" * 46)

    for articulo in matriz_inventario:
        # Formato de fila: [Código, Nombre, Stock actual, Stock mínimo]
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<25} | {cantidad_pedir:<18}")


def main():
    # Matriz con 5 artículos: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado Mecánico", 8, 15],
        ["ART-02", "Mouse Inalámbrico", 25, 20],
        ["ART-03", "Monitor 24 pulgadas", 4, 10],
        ["ART-04", "Cable HDMI 2m", 30, 30],
        ["ART-05", "Memoria USB 64GB", 12, 25]
    ]

    generar_reporte_inventario(inventario)


# Punto de entrada del programa
if __name__ == "__main__":
    main()