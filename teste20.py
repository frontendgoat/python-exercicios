#jogo de adivinhação
from random import choice
resp = int(input('digite um valor de 1 a 5: '))
lista = [1,2,3,4,5]
n = choice(lista)
if resp == n:
    print('voce acertou o valor')
else:
    print('voce errou o valor, que era {}'.format(n))
