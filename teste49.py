# maior ou menor de idade de acordo com a data de nascimento
from datetime import date

hoje = date.today().year
contador = int(input('quantas pessoas deseja conferir a maior/menor idade?'))
ma = 0
me = 0
for c in range (0, contador):
    dob = int(input(f'qual a data de nascimento da {c}a. pessoa?'))
    if hoje - dob > 0 and hoje > dob:
    
        if hoje - dob >= 18:
            ma += 1
        elif hoje - dob < 18:
            me += 1
else:
     print('idade inválida')

print(f'na lista existem {ma} pessoas na maior idade e {me} pessoas na menor idade')
        