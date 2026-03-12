print("BIENVENIDOS A CINE COLOMBIA")
edad = int(input("Ingresa tu edad: "))

if edad <= 12:
    precio = 8000
elif edad <= 59:
    precio = 12000
else:
    precio = 9000

print("Total a pagar:", precio)