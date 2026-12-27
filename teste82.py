from random import randint
from time import sleep

jogos = []
dados = list()

print('='*30)
print(f'{"ALEATORIZADOR SENNA":^30}')
print('='*30)

quant = int(input('quantas vezes quer sortear? '))
print('<' * 5,f'SORTEANDO {quant} JOGOS','>' *5)
for v in range (0, quant):
    sleep(0.5)
    while len(dados) < 6:
         n = randint(1,60)
         if n not in dados:
              dados.append(n)

    dados.sort()
    jogos.append(dados[:])
    dados.clear()
    print(jogos[v])
print('='*30)
