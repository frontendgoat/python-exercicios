age = int(input('qual a idade do atleta:'))

if age < 9:
    print('atleta mirim')
elif age < 14:
    print('atleta infantil')
elif age < 19:
    print('atleta junior')
elif age <= 20:
    print('atleta senior')
else:
    print('atleta master')