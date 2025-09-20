print("Es mi primer programa con if en python")

nota_alum=input("Introduce un numero:")
def evaluacion(nota):
	resultado="aprobado"
	if nota<5:
		resultado="suspenso"
		return resultado
print(evaluacion(int(nota_alum)))
	

	


	
	


