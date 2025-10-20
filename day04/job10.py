def ft_fonction(n):
	if not isinstance(n, int):
		return "erreur"
	elif  n  < 0 :
		return "erreur"
	elif n % 2 == 0:
		print("Pair:", n)
	else:
		print("Impair:", n)
ft_fonction(-5)
ft_fonction(11)
ft_fonction(10)

