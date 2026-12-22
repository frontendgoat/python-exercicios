pessoas = list()
dados = list()
mainome = []
mennome = []
maior = menor = c = 0

while True:
    dados.append(str(input('nome: ')).title().strip())
    dados.append(float(input('peso: ')))
    pessoas.append(dados[:])
    dados.clear()

    resp = ''
    while resp not in ('s','n'):
        resp = str(input('deseja continuar? [s/n] ')).strip().lower() [:1]
    if resp == 'n':
        break

for c in range (len(pessoas)):
    if c == 0:
        menor = pessoas[c][1]

    if pessoas[c][1] >= maior:
        maior = pessoas[c][1]
        mainome.append(pessoas[c][0])

    elif pessoas[c][1] <= menor:
        menor = pessoas[c][1]
        mennome.append(pessoas[c][0])

print('='* 30)
print(f'{"FINAL":^30}')
print('='* 30)

print(f''' foram cadastradas {len(pessoas)} pessoas
o peso da pessoa mais leve é {menor} de nome {mennome}
o peso da pessoa mais pesada é {maior} de nome {mainome}''')
