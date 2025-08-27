import random

# Dimenzija matrice
N = 7

# Generiranje matrice 7x7 s nasumičnim brojevima od 1 do 9
matrica = [[random.randint(1, 9) for _ in range(N)] for _ in range(N)]

# Ispis matrice
print("Generirana matrica:")
for red in matrica:
    print(red)

# Izračun zbroja elemenata na rubovima matrice
zbroj_rubova = sum(matrica[0]) + sum(matrica[-1])  # Gornji i donji red
for i in range(1, N-1):
    zbroj_rubova += matrica[i][0] + matrica[i][-1]  # Lijevi i desni rub

# Ispis rezultata
print("\nZbroj elemenata na rubovima matrice:", zbroj_rubova)
