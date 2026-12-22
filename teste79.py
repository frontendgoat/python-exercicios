lista = [[], []]


for c in range(1,8):
    n = (int(input(f'digite o {c} número: ')))
    if n % 2 == 0 :
        lista[0].append(n)
    else: 
        lista[1].append(n)

print('='* 30)
print(f'{"FINAL":^30}')
print('='* 30)

print(f'os números pares são {sorted(lista[0])}')
print(f'os números impares são {sorted(lista[1])}')
    
