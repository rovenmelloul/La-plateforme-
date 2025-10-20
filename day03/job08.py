A = int(input("Valeur1 \n"))
B = int(input("Valeur2 \n"))
C = int(input("Valeur3 \n"))

if A == B == C:
	print("Triangle equilatéral")
elif A == B or B == C or A == C:
	if A**2 + B**2 ==C**2 or C**2 + B**2 == A**2 or A**2 + C**2 == B**2:
		print("Triangle isocèle rectangle")
elif A**2 + B**2 ==C**2 or C**2 + B**2 == A**2 or A**2 + C**2 == B**2:
	print("Triangle rectangle")
elif A == B or B == C or A == C:
	print("Triangle isocèle")
else:
	print("triangle quelconque")