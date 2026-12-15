numeros= (int(input('digite um número: ')),int(input('digite um número: ')),int(input('digite um número: ')),int(input('digite um número: ')))

for n in numeros:
    print(n, end=' ')
print(f'\n o número 9 foi digitado {numeros.count(9)} vezes')

if 3 not in numeros:
     print('o numero 3 nao foi digitado')
else:
    print(f'o numero 3 apareceu pela primeira vez na posicao{numeros.index(3)}')
print('os numeros pares foram: ')
for n in numeros:
    if n % 2 == 0:
        print(f'{n}', end = ' ')

