vainilla = 0
fresa = 0
chocolate = 0

for i in range(5):
    sabor = input("Elija el sabor: (vainilla, fresa, chocolate): ").lower()
    if sabor == "vainilla":
        vainilla += 1
    elif sabor == "fresa":
        fresa += 1
    elif sabor == "chocolate":
        chocolate += 1
    else:
        print("Sabor No Valido")

print("Pedidos totales: ")
print("Vainilla", vainilla)
print("Fresa", fresa)
print("Chocolate", chocolate)