pessoas = list()
dados = dict()
soma = média = 0
while True:
    dados['nome'] = input('nome:')
    dados['sexo']  = input('sexo:').strip().upper() [:1]

    while dados['sexo'] not in ('M','F'):
        dados['sexo'] =input('ERRO!  digite somente [M/F]:  ').strip().upper() [:1]

    dados['idade'] = int(input('idade:'))
    soma += dados['idade']
    pessoas.append(dados.copy())
    dados.clear()

    r = input('deseja continuar? [S/N]: ').strip().upper() [:1]
    while r not in ('S','N'):
        print('ERRO!',end=' ')
        r = input('deseja continuar? [S/N]: ').strip().upper() [:1]

    if r == 'N':
        break


print(f'ao todo foram cadastradas {len(pessoas)} pessoas')
média = soma / len(pessoas)
print(f'a média de idade foi {média:.2f}')
print('as mulheres cadastradas foram ')

for p in pessoas:
    if p['sexo'] == 'F':
        print(p["nome"],end=' ')
print()

print('lista de pessoas com idade acima da média: ')
for p in pessoas:
    if p['idade'] > média:
        print(f'{p["nome"]} ; sexo = {p["sexo"]} ; idade = {p["idade"]}')
print()
