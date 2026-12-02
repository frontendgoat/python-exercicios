idade = int(input('qual a sua idade '))
a = 18
if idade < a:
    print('ainda nao e hora de se alistar')
    print('ainda falta {}'.format(a - idade))
elif idade == a:
    print('esta na hora de se alistar')
else:
    print('ja passou da hora de se alistar, esta {} anos atrasado'.format(idade - 18))
