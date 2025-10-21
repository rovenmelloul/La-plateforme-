def cesar_simple(message, decalage):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    resultat = ""
    
    for char in message:
        if char.lower() in alphabet:  # si c'est une lettre
            # trouver la position de la lettre dans l'alphabet
            pos = alphabet.index(char.lower())
            # calculer la nouvelle position avec le décalage
            nouvelle_pos = (pos + decalage) % 26
            # remettre la lettre en majuscule si nécessaire
            if char.isupper():
                resultat += alphabet[nouvelle_pos].upper()
            else:
                resultat += alphabet[nouvelle_pos]
        else:
            # laisser les autres caractères inchangés
            resultat += char
    
    return resultat

# Exemple
print(cesar_simple("Bonjour Jules!", 4))