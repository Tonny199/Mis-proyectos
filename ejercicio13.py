print("Numro de asignaturas de año escolar 2025")

print("asignaturas: Matematicas, Ingles, Fisica, Programacion")

option= input("Introduce el numero de asinaturas: ")

asignaturas=option.lower()

if asignaturas in ("Matematicas","Ingles","fisica","Programacion"):
	print("Esta en la lista de asignaturas "+asignaturas)
else:
	print("No se reconoce esta asinaturas")