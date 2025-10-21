
def draw_rectangle(width, height):
    
 	# ligne du haut
    print('|' + '-' * (width - 2) + '|')
    
    # lignes du milieu
    for _ in range(height - 2):
        print('|' + ' ' * (width - 2) + '|')
    
    # ligne du bas
    if height > 1:
        print('|' + '-' * (width - 2) + '|')
        
draw_rectangle(0, 10)