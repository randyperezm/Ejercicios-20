print("BIENVENIDOS AL GIMNASIO")

edad = int(input("Ingresa tu edad: "))

if edad < 13:
    print("No pueden ingresar")
elif edad <= 17:
    print("Pertenece a la clase juvenil")
elif edad <= 59:
    print("Pertenece a la clase general")
else:
    print("Pertenece a la clase senior")