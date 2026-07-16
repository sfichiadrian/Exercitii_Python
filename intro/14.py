def fnc(l):
    val_min = min(l)
    val_max = max(l)
    poz_min = l.index(val_min)
    poz_max = l.index(val_max)
    if poz_min < poz_max:
        return l[poz_min : poz_max + 1]
    else:
        return l[poz_max : poz_min + 1]