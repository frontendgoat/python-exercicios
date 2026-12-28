from random import randint
from operator import itemgetter
from time import sleep
jogo = {'jogador1': randint(1,6),
'jogador2': randint(1,6),
'jogador3': randint(1,6),
'jogador4': randint(1,6)}
ranked = list()

ranked = sorted(jogo.items(),key=itemgetter(1),reverse=True)
print(' ','='*10,'RANKING','='*10)
for i,v in enumerate(ranked):
    print(f'    {i+1}lugar: {v[0]} com {v[1]}')
    sleep(1)