alimento = 0
juguete = 0
accesorio = 0

for i in range(10):

    categoria = input("Categoría (alimento, juguete, accesorio): ")
    valor = int(input("Valor de la compra: "))

    if categoria == "alimento":
        alimento += valor

    elif categoria == "juguete":
        juguete += valor

    elif categoria == "accesorio":
        accesorio += valor

print("Total en alimento:", alimento)
print("Total en juguete:", juguete)
print("Total en accesorio:", accesorio)

if alimento > juguete and alimento > accesorio:
    mayor = "alimento"

elif juguete > alimento and juguete > accesorio:
    mayor = "juguete"

else:
    mayor = "accesorio"

print("Categoría que generó más dinero:", mayor)