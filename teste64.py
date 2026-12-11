print('=' *30)
print(f'{"BANCO BIMAS":^30}')
print('=' *30)
valor = int(input('digite o valor que deseja sacar: '))
total = valor 
ced = 100
totced = 0
while True:
    if total >= ced:
        total -= ced
        totced += 1
    else:
        print(f' {totced} cédulas de {ced}')
        if ced == 100:
            ced = 50
            totced = 0
        elif ced == 50:
            ced = 20
            totced = 0
        elif ced == 20:
            ced = 10
            totced = 0
        elif ced == 10:
            totced = 0
            ced = 1
        if total == 0:
            break
        
print('=' *30)
print(f'{"FIM DO PROGRAMA":^20}')
print('=' *30)

