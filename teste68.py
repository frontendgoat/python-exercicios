from random import randint
valor = []
for c in range (0,5):
    valor.append(randint(0,100))
    if c == 0:
        maior = valor[c]
        menor = valor[c]
    elif valor[c] > maior:
        maior = valor[c]
    elif valor[c] < menor:
        menor = valor [c]

tupla = tuple(valor)
for c in range (0,5):
    print(tupla[c], end = ' ')
print(f'''\no menor valor ta na posicao {tupla.index(menor) } da tupla
o maior valor ta na posicao {tupla.index(maior)} da tupla''')

