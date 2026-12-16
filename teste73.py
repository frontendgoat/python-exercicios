numeros = list()

while True:
    valor = int(input('digite um número: '))
    if valor not in numeros:
        numeros.append(valor)
    flag = str(input('deseja continuar? [s/n]')).strip().lower() [0]
    while flag not in 'sn':
        print('reposta inválida.')
        flag = str(input('deseja continuar? [s/n]')).strip().lower() [0]
    if flag == 'n':
        break
print('-' * 20)
print(f' Os  valores únicos digitados foram {sorted(numeros)}')