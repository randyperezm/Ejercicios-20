contador = 0

precio = int(input("Precio del balon: "))
if precio > 100000:
    contador = contador + 1

precio = int(input("Precio de la raqueta: "))
if precio > 100000:
    contador = contador + 1

precio = int(input("Precio de los guantes: "))
if precio > 100000:
    contador = contador + 1

precio = int(input("Precio de los zapatos deportivos: "))
if precio > 100000:
    contador = contador + 1

precio = int(input("Precio de la camiseta deportiva: "))
if precio > 100000:
    contador = contador + 1

precio = int(input("Precio de la bicicleta: "))
if precio > 100000:
    contador = contador + 1

print("Productos que cuestan más de 100000:", contador)