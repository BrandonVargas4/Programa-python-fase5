# Matriz de inventario
inventario = [
    [101, "Mouse", 5, 10],
    [102, "Teclado", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "USB", 20, 15],
    [105, "Impresora", 2, 5]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar resultados
print("LISTA DE PEDIDOS")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("---------------------------")
    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    
    