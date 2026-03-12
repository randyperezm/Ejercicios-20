precio_cafe = 4000
precio_capuchino = 7000
precio_pastel = 6000

total_dia = 0

while True:

    producto = input("Producto (cafe, capuchino, pastel) o escribir salir: ")

    if producto == "salir":
        break

    cantidad = int(input("Cantidad: "))

    if producto == "cafe":
        total = cantidad * precio_cafe

    elif producto == "capuchino":
        total = cantidad * precio_capuchino

    elif producto == "pastel":
        total = cantidad * precio_pastel

    else:
        print("Producto no válido")
        continue

    if total > 20000:
        descuento = total * 0.10
        total = total - descuento

    print("Total a pagar:", total)

    total_dia += total

print("Total acumulado del día:", total_dia)