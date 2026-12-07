r = 0
n1 = int(input('digite um numero: '))
n2 = int(input('digite outro número: '))
while r != 5:
    r = int(input('''[1] somar \n [2] multiplicar \n[3] maior \n[4] novos números\n [5]sair do programa:\n '''))
    if r == 1:
            print(n1 + n2)
    elif r == 2:
        print(n1*n2)
    elif r == 3:
        if n1 > n2:
                print(n1)
        elif n2 > n1: 
                print(n2)
        else:
            print('os dois valores sao iguais')
    elif r == 4:
            
            print(' digite o valor novamente')
            n1 = int(input('digite um numero'))
            n2 = int(input('digite outro número\n'))
    elif r == 5:
          print('finalizando o programa...')
    else:
          print('valor inválido')
print('fim do programa')