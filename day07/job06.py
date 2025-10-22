def arrondir_notes(notes):
    notes_arrondies = []
    for i in notes:
        if i >= 40:
            prochain_multiple_5 = ((i // 5) + 1) * 5
            if prochain_multiple_5 - i < 3:
                i = prochain_multiple_5
        notes_arrondies.append(i)
    return notes_arrondies


notes = [83, 29, 57, 82, 38, 99]
print(arrondir_notes(notes))  