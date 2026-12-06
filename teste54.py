p1 = int(input('digite o primeiro termo da sua PA: '))
r = float(input('digite a razao da sua PA: '))
c = 0
ut = p1
while c <= 9:
    ut += r
    c += 1 
print(f'o décimo termo de {p1} na razao {r} é {ut}')