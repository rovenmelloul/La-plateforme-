def ft_fonction(type, saison):
	match type :
		case "fruits":
			match saison:
				case "hiver":
					return "orange, mandarine et kiwi"
				case "été":
					return "Poire, fraise, cassis"
		case "legume":
				match saison:
					case "hiver":
						return "carotte, topinambour, endive"
					case "été":
						return "artichaut, aubergine,navet"
		case _:
			return "erreur"
print(ft_fonction("fruits", "hiver"))
print(ft_fonction("legume", "hiver"))
print(ft_fonction("fruits", "été"))
print(ft_fonction("legume", "été"))
