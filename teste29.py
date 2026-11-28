n1 = float(input('qual o primeiro valor:'))
n2 = float(input('qual o segundo valor: '))

if n1 > n2:
    print(' o {} e maior '.format(n1))
elif n2 > n1:
    print('o {} e maior'.format(n2))
else:
    print('os dois valores sao iguais')
