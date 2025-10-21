def distance_phare(marches, hauteur_cm):
    # Distance pour descendre et remonter une fois (en cm)
    distance_par_voyage = marches * hauteur_cm * 2
    
    # Le gardien va aux WC 5 fois par jour
    distance_par_jour = distance_par_voyage * 5
    
    # Sur une semaine (7 jours)
    distance_par_semaine_cm = distance_par_jour * 7
    
    # Conversion en mètres
    distance_par_semaine_m = distance_par_semaine_cm / 100
    
    # Affichage
    print(f"Pour {marches} marches de {hauteur_cm} cm, le gardien parcourt {distance_par_semaine_m:.2f} m par semaine.")

# Exemple
distance_phare(20, 15)
