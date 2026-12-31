from random import randint
from time import sleep
numeros = list()


def sorteia(list):
    print('sorteando...')
    
    for c in range (0,5):
        n = randint(0,100)
        list.append(n)
        print(f'{n}',end=' ',flush=True)
        sleep(0.5)

def somaPar(func):
    soma = 0
    for c in func:
        if c % 2 == 0:
            soma += c
    print(f'a soma de numeros pares sorteados foi {soma}')

sorteia(numeros)
print()
sleep(1)
somaPar(numeros)
