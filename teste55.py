p1 = int(input('digite o primeiro termo da sua PA: '))
r = float(input('digite a razao da sua PA: '))
c = 1
ut = p1
while c <= 10:
    ut += r
    c += 1 
print(f'o décimo termo de {p1} na razao {r} é {ut}')
m = int(input('quer mostrar mais quantos termos ?'))
i = 1
while i <= m:
    ut += r
    i += 1
print(f'agora ficou {ut}')
