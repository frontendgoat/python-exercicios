#média de 2 notas
nome = input('qual o nome do aluno? ')
n1 = float(input('qual a primeira nota: '))
n2 = float(input('qual a segunda nota: '))
m = (n1 + n2) / 2

print('a média do aluno {} é {:2.2f}'.format(nome,m))