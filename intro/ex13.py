def fnc(l):
    rez = []
    for i in l:
        t = str(i)
        if len(t) % 2 == 0 and t == t[::-1]:
            rez.append(i)
    return rez