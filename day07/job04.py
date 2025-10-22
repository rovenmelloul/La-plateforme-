def cesar_simple(message, decalage):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    resultat = ""
    
    for char in message:
        if char in alphabet: 
            pos = alphabet.index(char)
            nouvelle_pos = (pos + decalage) % 26
            resultat += alphabet[nouvelle_pos]
        else:
            resultat += char  # laisse les autres caractères inchangés
    
    return resultat

# Exemple
print(cesar_simple("bonjour jules!", 4))