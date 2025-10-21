def draw_triangle(height):
    if height <= 0:
        print("Hauteur invalide.")
        return

    # lignes du haut
    for i in range(height - 1):
        print(" " * (height - i - 1) + "/" + " " * (2 * i) + "\\")

    # base du triangle
    print("/" + "_" * (2 * (height - 1)) + "\\")
    
# Exemple :
draw_triangle(3)