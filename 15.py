total_recaudado = 0
carros = 0
motos = 0

mayor_pago = 0
placa_mayor = ""

for i in range(8):

    placa = input("Placa: ")
    tipo = input("Tipo (carro/moto): ")
    horas = int(input("Horas parqueado: "))

    if tipo == "carro":
        pago = horas * 4000
        carros += 1

    elif tipo == "moto":
        pago = horas * 2000
        motos += 1

    total_recaudado += pago

    if pago > mayor_pago:
        mayor_pago = pago
        placa_mayor = placa

print("Total recaudado:", total_recaudado)
print("Carros:", carros)
print("Motos:", motos)
print("Vehículo que pagó más:", placa_mayor, "con", mayor_pago)