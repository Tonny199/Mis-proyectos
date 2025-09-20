print("programa de bacas para familias sin recursos")

estudiante_distancia=int(input("Introduce la distancia en Km: "))
print(estudiante_distancia)

salario_familia=int(input("Introduce salario anual de la familia: "))
print(salario_familia)

familia_numerosa=int(input("Introduce la cantidad de hijo: "))
print(familia_numerosa)

if estudiante_distancia>30 or salario_familia<=1200 and familia_numerosa>4:
	print("Tiene que recibir la beca cumple los requisitos.")
else:
	print("No puede recibir la beca no cumple con los requisitos.")
