
liste = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]

i = 0
while i < 9:  
    partie_entière = 0
    partie_décimale = liste[i] - int(liste[i]) 
    while partie_entière + 1 <= liste[i]:
        partie_entière += 1
    if partie_décimale >= 0.5:
        liste[i] = partie_entière
        liste[i] += 1
    else:
        liste[i] = partie_entière
    i += 1

n = 9
j = 0
while j < n:
    k = 0
    while k < n - 1:
        if liste[k] > liste[k + 1]:
            temp = liste[k]
            liste[k] = liste[k + 1]
            liste[k + 1] = temp
        k += 1
    j += 1

print(liste)