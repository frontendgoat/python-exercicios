Maior = homens = mulheres = 0
while True:
    print('-='*10)
    print(f'{"cadastre uma pessoa":^20}')
    print('-='*10)

    sexo = str (input('digite o sexo [M/ F]: ')).strip().lower() [0]
    while sexo not in'mf':
        sexo = str (input('digite o sexo [M/ F]: ')).strip().lower() [0]
    
    idade = int(input('digite a idade: '))
    print('-='*10)

    r = str(input('deseja continuar? [S / N: ]')).strip().lower() [0]
    while r not in'sn':
       r = str(input('deseja continuar? [S / N: ]')).strip().lower() [0] 
    print('-='*10)

    if idade >= 18:
        Maior += 1
    if sexo == 'm':
        homens += 1
    if sexo == 'f' and idade > 20:
        mulheres += 1
    if r == 'n':
        break
print(f'''das digitadas {Maior} pessoas tem maiores que 18 anos
{homens} homens  e {mulheres} mulheres acima de 20 anos foram cadastrados''')
