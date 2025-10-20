liste = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
nouvelle_liste = []

for x in liste:
    existe = 0
    for y in nouvelle_liste:
        if x == y:
           existe  = 1
    if existe == 0:
        nouvelle_liste += [x]

print(nouvelle_liste)