# taller-python-natalia
taller de python-problema 3 inventario-Natalia Alvarado
# Problema 3 - Inventario
# Estudiante: Natalia Alvarado
# Curso: Fundamentos de Programación - UNAD
# Fase 5 - Evaluación Final POA

# Entrada: Matriz con 5 artículos
# [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    [101, "Cuadernos", 3, 10],
    [102, "Lapiceros", 15, 10],
    [103, "Borradores", 2, 8],
    [104, "Reglas", 12, 12],
    [105, "Colores", 5, 15]
]

# Proceso: Función que calcula cuánto hay que pedir
def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Salida: Nombre del artículo y cantidad exacta a solicitar
print("LISTA DE REABASTECIMIENTO")
print("--------------------------")
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    pedir = cantidad_a_pedir(stock_actual, stock_minimo)
    print(nombre, "-", pedir, "unidades")
