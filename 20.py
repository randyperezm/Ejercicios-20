total_recaudado = 0

basico = 0
premium = 0
familiar = 0

for i in range(10):

    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    plan = input("Tipo de plan (basico, premium, familiar): ")

    if edad < 18:
        print("registro juvenil")

    if edad >= 60:
        print("beneficio senior")

    if plan == "basico":
        total_recaudado += 50000
        basico += 1

    elif plan == "premium":
        total_recaudado += 90000
        premium += 1

    elif plan == "familiar":
        total_recaudado += 130000
        familiar += 1

if basico > premium and basico > familiar:
    mas_vendido = "basico"

elif premium > basico and premium > familiar:
    mas_vendido = "premium"

else:
    mas_vendido = "familiar"

print("Total recaudado:", total_recaudado)
print("Plan básico:", basico)
print("Plan premium:", premium)
print("Plan familiar:", familiar)
print("Plan más vendido:", mas_vendido)