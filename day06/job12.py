def tri(l):
    n = 0
    for _ in l:
        n += 1
    i = 0
    while i < n:
        j = 0
        while j < n - 1:
            if l[j] > l[j + 1]:
                l[j], l[j + 1] = l[j + 1], l[j]
            j += 1
        i += 1
    return l

print(tri([5, 1, 4, 2, 8]))

# L = [8, 24, 27, 48, 2,16, 9, 102, 7, 84, 91]

# L_result = []

# for i in L:
#     j = 0
#     for element in L_result:
#         if i > element:
#             j += 1
#         else:
#             break
#     L_result.insert(j, i)

# print(L)
# print(L_result)

# for i in range(len(L)): for j in range(i+1, len(L)): if L[i] > L[j]: L[i], L[j] = L[j], L[i]