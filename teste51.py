from random import choice
lista = [1,2,3,4,5,6,7,8,9,10]
r  =  -1
n = 0
while r != n:
    r = int(input('digite um valor:'))
    n = choice(lista)
print(f'você acertou. o valor era {n}')