# definiçāo de um input
sum = (input('digite algo: '))
print( 'o tipo primitivo desse valor é {}'.format(type(sum)))
print('só tem espacos? {}'.format(sum.isspace()))
print('é um numero ?{}'.format(sum.isnumeric()))
print('sao letras?{}'.format(sum.isalpha()))
print('tem numeros e letras? {}'.format(sum.isalnum()))