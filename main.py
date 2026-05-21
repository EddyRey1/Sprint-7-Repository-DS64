from misfunciones import calcular_total, aplicar_descuento


print("Holiiis!")
print("Welcome to the world of programming")

# Ejemplo

precio = 10
cantidad = 5
descuento = 0.2

total = calcular_total(precio,cantidad)
print(f"total sin descuento: {total}")

total_con_descuento = aplicar_descuento(total, descuento)
print(f"Total con descuento {total_con_descuento}")
