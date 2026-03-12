horas = int(input("Ingrese cuantas horas estuvo el carro en el parqueadero: "))

if horas == 1:
    total = 5000
else:
    total = 5000 + (horas - 1) * 3000

print("Total a pagar:", total)