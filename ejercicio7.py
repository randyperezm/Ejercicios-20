hora = int(input("Ingresa la hora de llegada (0-23): "))

if 6 <= hora <= 11:
    print("Mañana")
elif 12 <= hora <= 17:
    print("Tarde")
elif 18 <= hora <= 22:
    print("Noche")
else:
    print("Fuera del horario")