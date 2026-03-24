### EJ 1: Caja de kiosko ###
# Alumno: Facundo González #

acumulador_total_final = 0.0
acumulador_total_sin_ahorro = 0.0
acumulador_ahorro = 0.0
promedio_productos = 0

# validaciones iniciales
nombre_cliente = input("Escriba su nombre > ")
while not nombre_cliente.isalpha():
    print(" >> Solo se admiten letras! <<")
    nombre_cliente = input("Escriba su nombre > ")

cantidad_productos = input("Cantidad de productos a comprar > ")
while not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
    print(" >> Solo se aceptan valores numéricos mayores a 0 <<")
    cantidad_productos = input("Cantidad de productos a comprar > ")

# carga de productos
resumen = f"""\n\nCliente: {nombre_cliente}
Cantidad de productos: {cantidad_productos}\n"""

cantidad_productos = int(cantidad_productos)
for i in range(1, cantidad_productos+1):

    precio = input(f"Valor del producto {i} > $")
    while not precio.isdigit() or float(precio) <= 0.0:
        print(" >> Ingrese valores correctos << ")
        precio = input(f"Valor del producto {i} > $")
    precio = float(precio)

    descuento = input("¿Tiene descuento? S/N > ")
    while descuento.lower() not in ["s", "n"]:
        print(" >> Ingrese una opcion correcta << ")
        descuento = input("¿Tiene descuento? S/N > ")
    
    precio_final = precio * 0.9 if descuento.lower() == "s" else precio

    acumulador_total_final += precio_final
    acumulador_total_sin_ahorro += precio
    acumulador_ahorro += precio - precio_final
    promedio_productos = acumulador_total_final / cantidad_productos

    resumen += f"Producto {i} - Precio: ${precio:.2f}\t Descuento (S/N): {descuento.lower()}\n"

resumen+=f"""\nTotal sin descuentos: ${acumulador_total_sin_ahorro:.2f}
Total con descuentos: ${acumulador_total_final:.2f}
Ahorro: ${acumulador_ahorro:.2f}
Promedio por producto: ${promedio_productos:.2f}
"""
print(resumen)
    

    