def ft_fonction(chaine):
    i = 0
    while i < len(chaine):
        if chaine[i] == 'e':
            return True 
        i += 1
    return False

texte = input("Entrez une chaîne : ")

if ft_fonction(texte):
    print("La chaîne contient au moins un 'e'.")
else:
    print("La chaîne ne contient pas de 'e'.")

 # autre possibilité plus simple 
exa = "lucie"

if "e" in exa :
    print(" y'a un e")
else :
	print(" pas de e")