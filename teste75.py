n = list()
while True:
    n.append(int(input('digite um número: ')))

    r =''
    while r not in ('s', 'n'):
        r = str(input('deseja continuar? [s/n] ')).strip().lower() [:1]

    if r == 'n':
        break

print('='*20)
print(f'{len(n)} números foram digitados \n')
print(f'a lista ordenada de forma decrescente é {sorted(n, reverse = True)}' if len(n) > 1 else ' nao e possivel organizar a lista\n')
print('o número 5 está na lista' if 5 in n else 'o número 5 não esta na lista')