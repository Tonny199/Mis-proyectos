emeil=False
miEmail=input("Introduce tu coreo electronico: ")

for i in miEmail:

	if (i=="@"):

		emeil=True

if emeil:
	print("Es correcto")
else:
	print("Es incorrecto")
	
	