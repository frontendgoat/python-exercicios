# lista de pares ou impares de um lista maior feita de forma diferente
n = list()
par = list()  
impar = list()

c = 0
while True:
    n.append(int(input('digite um número: ')))

    if n[c] % 2 == 0:
       par.append(n[c])

    else:
       impar.append(n[c])

    r =' '
    while r not in ('s' , 'n'):
        r = str(input('deseja continuar? [s/n] ')).strip().lower() [:1]

    c += 1
    if r == 'n':
     break
print(f''' a lista completa é {n}
a lista só de números pares é {par}
a lista so de números impares é {impar}''')
