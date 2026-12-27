alunos = []

print('='* 30)
print(f'{"PROGRAMA DE NOTAS":^30}')
print('='* 30)

while True:
    nome = str(input('nome:')).strip().title()
    nota1 = float(input('nota 1: '))
    nota2 = float(input('nota 2: '))
    media = ( nota1 + nota2 ) / 2

    alunos.append([nome,[nota1,nota2], media])

    r = ''
    while r not in ('s', 'n'):
        r = str(input('deseja continuar? [s/n]: ')).strip().lower() [:1]
    if r == 'n':
        break

print('='* 30)
print(f'{"FINAL":^30}')
print('='* 30)

print(f'{"ALUNO":<4}  {"NOME":^13} {"MÉDIA":>8}')

for i , (nome, media) in enumerate(alunos):
    print(f'{i:<4}  {nome:^13} {media:>8.1f}')

while True:
    
    flag = int(input('qual o número do aluno deseja saber a nota? (digite 999 para sair): ')) 

    if flag == 999:
        print('finalizando...')
        break

    if 0 <= flag < len(alunos):  
        print('='* 30 )
        print(f'notas de {alunos[flag][0]} : {alunos[flag][1][0]:.1f} e {alunos[flag][1][1]:.1f}')
        print('='* 30 )
    else: 
        print('aluno nao encontrado.')