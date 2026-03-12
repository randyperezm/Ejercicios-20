precio_cono = 3000
precio_vaso = 4000
precio_banana = 9000

total_vendido = 0
clientes = 0

cont_cono = 0
cont_vaso = 0
cont_banana = 0

while True:

    producto = input("Producto (cono, vaso, banana split): ")
    cantidad = int(input("Cantidad: "))
    
    clientes += 1

    if producto == "cono":
        total = cantidad * precio_cono
        cont_cono += cantidad

    elif producto == "vaso":
        total = cantidad * precio_vaso
        cont_vaso += cantidad

    elif producto == "banana split":
        total = cantidad * precio_banana
        cont_banana += cantidad

    else:
        print("Producto no válido")
        continue

    total_vendido += total
    print("Total del cliente:", total)

    seguir = input("¿Otro cliente? (si/no): ")
    if seguir == "no":
        break


if cont_cono > cont_vaso and cont_cono > cont_banana:
    mas_vendido = "cono"
elif cont_vaso > cont_cono and cont_vaso > cont_banana:
    mas_vendido = "vaso"
else:
    mas_vendido = "banana split"

print("Total vendido:", total_vendido)
print("Clientes atendidos:", clientes)
print("Producto más pedido:", mas_vendido)