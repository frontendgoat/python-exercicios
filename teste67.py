brasileirao = ['flamengo','palmeiras','cruzeiro','fluminense','bahia','athletico pr','santos','bragantino','vasco da gama','athletico mg','sao paulo','corinthias','coritiba','ec vitoria','mirassol','gremio','botafogo','intenacional','remo','chapecoense']

print('os 5 primeiros colocados são: ')
print(brasileirao [0:5])
print('='*20 )

print('\n os últimos colocados são: ')
print(brasileirao[-5:])

while True:
    time = str(input('de qual time deseja saber a posiçao? ')).strip().lower()
    if time in brasileirao:
        break
    print('tente novamente.')
print(f'o time escrito esta na posicao {brasileirao.index(time) +1}')