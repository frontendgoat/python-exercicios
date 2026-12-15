brasileirao = ['flamengo','palmeiras','cruzeiro','fluminense','bahia','athletico pr','santos','bragantino','vasco da gama','athletico mg','sao paulo','corinthias','coritiba','ec vitoria','mirassol','gremio','botafogo','intenacional','remo','chapecoense']

print('os 5 primeiros colocados são: ')
for c in range (0,5):
    print(brasileirao [c])
print('='*20 )

print('os últimos colocados são: ')
for c in range ( -1, -6, -1):
    print(brasileirao[c])

print('os times organizados em ordem alfabética são:')
print(sorted(brasileirao))

time = str(input('qual time deseja saber a posicao na tabela?')).strip()
while time not in brasileirao:
    print('time inválido. tente novamente')
    time = str(input('qual time deseja saber a posicao na tabela?')).strip()
print(f'o time {time} esta na posicao {brasileirao.index(time) + 1} da tabela')

