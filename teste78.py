pessoas = list()
dados = list()
maior = menor = c = 0

while True:
    dados.append(str(input('nome: ')).title().strip())
    dados.append(float(input('peso: ')))

    if len(pessoas) == 0:
        maior = menor = dados[1]
    else:
        if dados[1] > maior:
            maior = dados[1]
        elif dados[1] < menor:
            menor = dados[1]

    pessoas.append(dados[:])
    dados.clear()

    resp = ''
    while resp not in ('s','n'):
        resp = str(input('deseja continuar? [s/n] ')).strip().lower() [:1]
    if resp == 'n':
        break

print('='* 30)
print(f'{"FINAL":^30}')
print('='* 30)

print(f' foram cadastradas {len(pessoas)} pessoas ')
print(f'o peso  mais leve é {menor} de : ',end='')

for p in pessoas:
    if p[1] == menor:
        print(f'[{p[0]}] ',end='') 
print()

print(f'O peso mais pesado é {maior} de :',end='')

for p in pessoas:
    if p[1] == maior:
        print(f'[{p[0]}] ', end='')

       


