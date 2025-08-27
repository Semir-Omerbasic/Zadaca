def funk1(a):
    print('Pozdrav', a + '!')

funk2 = lambda a: print('Dobrodošao', a + '!')

def funk3(funkcija):
    ime = 'Semir'
    funkcija(ime)

funk3(funk1)
