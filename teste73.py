numeros = list()

while True:
    valor = int(input('digite um número: '))

    if valor not in numeros:
        numeros.append(valor)
    
    flag = ' '
    while flag not in ('s', 'n'):
        flag = str(input('deseja continuar? [s/n]')).strip().lower() [:1]

    if flag == 'n':
        break

print('-' * 20)
print(f' Os  valores únicos digitados foram {sorted(numeros)}')