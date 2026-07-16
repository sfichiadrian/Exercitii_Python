def fnc(matrice):
    diag = []
    for i in range (len(matrice)):
        diag.append(matrice[i][i])
    diag.sort(reverse=True)
    return diag