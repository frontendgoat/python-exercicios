from random import randint
from time import sleep

jogos = []
dados = list()

print('='*30)
print(f'{"ALEATORIZADOR SENNA":^30}')
print('='*30)

quant = int(input('quantas vezes quer sortear?'))
for v in range (0, quant):
    sleep(0.5)
    while len(dados) < 6:
         n = randint(1,60)
         if n not in dados:
              dados.append(n)

    dados.sort()
    jogos.append(dados[:])

    print(jogos[v])
    dados.clear()

print('='*30)