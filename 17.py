total_dia = 0

corte = 0
cepillado = 0
tintura = 0

for i in range(7):

    nombre = input("Nombre del cliente: ")
    servicio = input("Servicio (corte, cepillado, tintura): ")
    valor = int(input("Valor pagado: "))

    total_dia += valor

    if servicio == "corte":
        corte += 1

    elif servicio == "cepillado":
        cepillado += 1

    elif servicio == "tintura":
        tintura += 1

if corte > cepillado and corte > tintura:
    mas_solicitado = "corte"

elif cepillado > corte and cepillado > tintura:
    mas_solicitado = "cepillado"

else:
    mas_solicitado = "tintura"

print("Total del día:", total_dia)
print("Clientes en corte:", corte)
print("Clientes en cepillado:", cepillado)
print("Clientes en tintura:", tintura)
print("Servicio más solicitado:", mas_solicitado)