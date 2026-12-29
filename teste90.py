time = list()
jogador = dict()
dados = list()
while True:
    jogador['nome'] = input('nome: ')
    jogador['partidas'] = int(input(f'quantas partidas {jogador["nome"]} jogou?'))

    for c in range (0,jogador['partidas']):
        dados.append(int(input(f'quantos gols {jogador["nome"]} fez na {c+1}.a partida? : ')))
    jogador['gols'] = dados[:]
    jogador['total'] = sum(dados)

    time.append(jogador.copy())
    jogador.clear()
    dados.clear()

    r = str(input('quer continuar? [S/N]: ')).strip().upper() [:1]
    while r not in ('S','N') :
        r = str(input('quer continuar? [S/N]: ')).strip().upper() [:1]
    if r == 'N':
        break

print(f'{"COD":^3}{"NOME":^10}{"GOLS":^20}{"TOTAL":^5}')

for c in range (0,len(time)):
    print(f'{c:^3}{time[c]["nome"]:^10}{str(time[c]["gols"]):^20}{time[c]["total"]:^5}')

while True:
    flag = int(input('digite o código do jogador que deseja saber os dados (999 para sair:)'))
    if flag == 999:
        break

    elif flag < 0 or flag >=len(time):
        print(' ERRO !!! JOGADOR INVÁLIDO ')

    else:
        print(f'LEVANTAMENTO DO JOGADOR {time[flag]["nome"]} : ')
        for i , g in enumerate(time[flag]['gols'], start=1):
            print(f'no {i} jogo fez {g} gols')
