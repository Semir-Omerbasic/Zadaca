def rekurzivna(a):
    if a == '':
        return ''
    return rekurzivna(a[1:]) + a[0]
