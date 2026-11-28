km = float(input('qual a distancia da sua viagem?'))

if km <= 200:
    p = km * 0.50
else:
    p = km * 0.45
print(' sua viagem vai valer {}'.format(p))