clases = int(input("Cuantas clases asististe en el mes: "))

if clases <= 5:
    print("Asistencia Baja")
elif clases <= 8:
    print("Asistencia Media")
else:
    print("Asistencia Alta")