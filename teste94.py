from time import sleep

def maior(*num):
    if len(num) == 0:
        print('nenhum valor foi digitado.')
        return
    else:
        m = num[0]
        print('='*20)
        print(f'ANALIZANDO VALORES')
        print('='*20)
        for i in range (0,len(num)):
                print(f'{num[i]} ',end='')
                sleep(0.4)
                if num[i] > m:
                    m = num[i]
        print()
        print(f'foram digitados {len(num)} valores. do qual {m} foi o maior')

fim = int(input('quantidade: '))
print('='*20)
lista = list()
for c in range (0,fim):
    lista.append(int(input(f'{c+1}.o número: ')))
maior(*lista)