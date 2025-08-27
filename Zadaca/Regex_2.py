import re

email = input('Unesite email: ')
eduid = input('Unesite eduid: ')

pattern1 = r'^[A-Za-z]+\.[A-Za-z]+@fpmoz\.sum\.ba$'
pattern2 = r'^[A-Za-z][A-Za-z]+\d*@sum\.ba$'

provjera1 = re.search(pattern1, email)
provjera2 = re.search(pattern2, eduid)

if provjera1:
    print('Validan email')
else:
    print('Email nije ispravan')
if provjera2:
    print('Ispravan eduid')
else:
    print('Eduid nije ispravan')
