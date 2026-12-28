from datetime import datetime
import os
dados = dict()
dados['nome'] = input('nome: ')

ano_nasc = int(input('ano de nascimento: '))
dados['idade'] = datetime.now().year - ano_nasc
dados['ctps'] = int(input('ctps (digite 0 se nao tiver): '))

if dados['ctps'] != 0:
    dados['ano de contratacao'] = int(input('ano de contratação: '))
    dados['o salário'] = float(input('digite o salário: '))
    dados['aposentadoria'] = (dados['ano de contratacao'] + 35) - ano_nasc
    
os.system('clear')
print(f'    ','='*10,'RESULTADO','='*10)

for k, v in dados.items():
    print(f'{k} é igual a {v}')

if dados['ctps'] != 0:
    print(f'Vai se aposentar com {dados["aposentadoria"]} anos (em {dados["ano de contratacao"] + 35}).')