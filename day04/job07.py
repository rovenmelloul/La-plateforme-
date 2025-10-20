def ft_fonction(language):
	match language:
		case "JavaScript":
			return "tu es un développeur web"
		case "python":
			return "tu es un développeur IA"
		case "Java":
			return "tu es un développeur logiciel"
		case "reactjs":
			return "tu es un développeur mobile"
		case _:
			return "un jour, je serai le meilleur développeur..."
print(ft_fonction("JavaScript"))
print(ft_fonction("python"))
print(ft_fonction("Java"))
print(ft_fonction("reactjs"))
print(ft_fonction("je fais rien"))