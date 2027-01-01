def jogador(n = '<desconhecido>', g =0 ):
    return f' O jogador {n} fez {g} gols'


nome = str(input('nome: '))
gols = str(input('quantos gols?: '))
if gols.isnumeric():
    gols = int(gols)
else:
    gols = 0

if nome.strip() == '':
    print(jogador(g=gols))
else:
    print(jogador(nome,gols))
    

