def ft_moyenne(a, b, c):
	return a , b , c 
Valeur1 = int(input("écrire les notes \n"))
Valeur2 = int(input("écrire les notes \n"))
Valeur3 = int(input("écrire les notes \n"))
resultat = ((Valeur1 + Valeur2 + Valeur3) / 3)
moyenne_etudiant = resultat
if moyenne_etudiant >= 15:
	print("Très bon élève")
elif moyenne_etudiant >= 11:
	print("Bon élève")
elif moyenne_etudiant >= 8:
	print("Élève moyen")
else :
	print("Élève devant faire des efforts")