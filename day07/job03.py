def tapis(n):
    
 	# ligne du haut
    print('+' + '-' * n + '+')
    
    # lignes du milieu
    for i in range(n + 1):
        print("|", end="")
        for j in range(n):
            if j == n - i - 1:  # position de la diagonale
                print(" ", end="")
            else:
                print("#", end="")
        print("|")
    
	# ligne du bas
    if n > 1:
        print('+' + '-' * n + '+')
        
tapis(5)