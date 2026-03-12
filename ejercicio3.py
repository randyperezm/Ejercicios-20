cafe = 4000
te = 3500
jugo = 5000

bebida = input("Que bebida desea? (cafe, te, jugo): ")
unidades = int(input("Cuantas unidades desea?: "))

if bebida == "cafe":
    total = cafe * unidades
elif bebida == "te":
    total = te * unidades
elif bebida == "jugo":
    total = jugo * unidades

print("Total a pagar:", total)