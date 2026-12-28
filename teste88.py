from time import sleep
jogador = dict()
dados = list()


jogador['nome'] = input('nome: ')
quant = int(input(f'quantas partidas {jogador["nome"]} jogou? '))

for c in range(0,quant):
    dados.append( int(input(f'quantos gols foram feitos na {c+1}a. partida? ')))

jogador['gols'] = dados.copy()
jogador['total'] = sum(dados)

print('='*40)
print(f'{"RESULTADO":^40}')
print('='*40)
sleep(1)

print(jogador)
print('-='*20)

for k,v in jogador.items():
    print(f'o campo {k} tem valor {v}')
    sleep(1)
print('-='*20)

print(f'o jogador {jogador["nome"]} jogou {quant} partidas')
print()

for i, v in enumerate(jogador['gols'], start=1):
    print(f'na partida {i} , fez {v} gols.')
print(f'foi um total de {jogador["total"]} de gols')