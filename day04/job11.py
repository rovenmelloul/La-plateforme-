def  time_to_text(minutes):
	if not isinstance(minutes, int):
		return "erreur"
	elif  minutes  < 0 :
		return "erreur"
	heures = minutes // 60
	reste_minutes = minutes % 60 
	print(f"{heures} heures et {reste_minutes} minutes")
time_to_text(119)
time_to_text(60)
time_to_text(6)
