import csv

# Unos podataka iz CSV datoteke
with open('rezultati.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # preskoči zaglavlje
    studenti = [(ime, prezime, int(bodovi)) for ime, prezime, bodovi in reader]

# Ispis studenata koji su položili ispit (bodovi > 49)
print("Položili su:")
for ime, prezime, bodovi in studenti:
    if bodovi > 49:
        print(f"{ime} {prezime} - {bodovi} bodova")
    else :
        exit
# Sortiranje po prezimenima
studenti_sortirani = sorted(studenti, key=lambda x: x[1])  # x[1] je prezime

print("\nSortirani studenti po prezimenima:")
for s in studenti_sortirani:
    print(s)

#Rang ocjena
ocjene = {
    "Nedovoljan": 1,
    "Dovoljan": 2,
    "Dobar": 3,
    "Vrlo dobar": 4,
    "Izvrstan": 5
}

for _, _, bodovi in studenti:
    if bodovi < 50:
        ocjene["Nedovoljan"] += 1
    elif bodovi <= 65:
        ocjene["Dovoljan"] += 1
    elif bodovi <= 80:
        ocjene["Dobar"] += 1
    elif bodovi <= 90:
        ocjene["Vrlo dobar"] += 1
    else:
        ocjene["Izvrstan"] += 1

print("\nRaspodjela ocjena:")
for ocjena, broj in ocjene.items():
    print(f"{ocjena}: {broj}")
