
Somaidades = 0
Médiaidades = 0
20 = 0
parametro = 0
mv = 'nenhum homen cadastrado'
for c in range (1,5):
    sexo = input(f'qual o sexo da {c}a. pessoa? [M / F]').strip().upper()[0]
    nome = input(f'qual e o nome da {c} pessoa? ').strip()
    idade = int(input(f'qual a idade do(a) {nome} ?'))

    if sexo == 'M' and parametro < idade:
        mv = nome
        parametro = idade
    if sexo == 'F' and idade < 20:
        f20 += 1
    Somaidades += idade
Mediaidades = Somaidades / 4
print(f' o homem mais velho e o de Nome {mv}')
print(f'Existem {f20} mulheres abaixo de 20 anos no grupo.')
print(f'a média de idades no grupo é {Mediaidades:.2f}')