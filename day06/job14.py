def my_long_word(n, texte):
    mots = []
    mot = ""
    
    for c in texte + " ":  
        if c != " " and c != ",":
            mot += c
        else:
            taille = 0
            for _ in mot:
                taille += 1
            if taille > n:
                mots += [mot]
            mot = ""
    
    resultat = ""
    for m in mots:
        resultat += m + " "
    
    return resultat[:-1]

texte = "La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance"
print(my_long_word(3, texte))

# def my_long_word(n, s): return [word for word in s.split() if len(word) > n]