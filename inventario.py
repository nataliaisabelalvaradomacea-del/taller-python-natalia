# Problema 3 - Inventario
# Natalia Alvarado

articulos = []

for i in range(5):
    print(f"\n--- Articulo {i+1} ---")
    nombre = input("Nombre del articulo: ")
    stock_actual = int(input("Stock actual: "))
    stock_minimo = int(input("Stock minimo: "))

    if stock_actual < stock_minimo:
        pedir = stock_minimo - stock_actual
    else:
        pedir = 0

    print(f"{nombre} - Cantidad a pedir: {pedir}")
    articulos.append((nombre, pedir))

print("\n--- RESUMEN FINAL ---")
for nombre, pedir in articulos:
    print(f"{nombre}: Pedir {pedir}")
