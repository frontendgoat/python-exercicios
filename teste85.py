aluno = dict()
dados = list()

aluno['nome'] = input('nome :').strip()
aluno['média'] = float(input('média: '))

if aluno['média'] >= 7:
    r = 'APROVADO'
else:
    r = 'REPROVADO' 

print(f'{"ALUNO":<8} {"MÉDIA":^5} {"RESULTADO":>10}')  
print(f'{aluno["nome"]:<8} {aluno["média"]:^5} {r:>10} ')
