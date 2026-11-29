n = int(input('digite um valor inteiro:'))
print(''' digite 
 [1] para binário
 [2] para octal
 [3] para hexadecimal''')
pick = int(input(''))

if pick == 1:
    print(' o valor em binario de {} é {}'.format(n,bin(n)[2:]))
elif pick == 2:
    print('o valor em octal de {} é {}'.format(n,oct(n)[2:]))
elif pick == 3:
    print('o valor em hexadecimal de {} é {}'.format(n,hex(n)[2:]))
else:
    print('Valor inválido, tente novamente.')
