print("verificacion de nota")

nota_alumno=int(input("Introduce la nota del nota_alumno: "))

if nota_alumno<5:
	print("suspenso")
elif nota_alumno<6:
	print("aprobado")
elif nota_alumno<7:
	print("Buena nota")
elif nota_alumno<9:
	print("notable")
else:
	print("sobresaliente")