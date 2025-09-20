contador=0

miEmail=input("Introduce tu coreo electronico: ")

for i in miEmail:
	if (i=="@" or i=="."):
		contador=contador+1
if contador==2:
	print("Es correcto")
else:
	print("Es incorrecto")