numeros = list()
par = list()
impar = list()
while True:

    numeros.append(int(input('digite um número :')))
    r = ''
    while r not in ('s', 'n'):
        r = input('deseja continuar [s/n]').strip().lower() [:1]
    if r == 'n':
        break

for c in numeros:
    if c % 2 == 0:
        par.append(c)
    else:
        impar.append(c)

print(f'os valores pares digitados foram {par} \n os valores impares digitados foram {impar}')