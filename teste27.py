r1 = int(input('qual o valor da primeira reta:'))
r2 = int(input('qual o valor da segunda reta: '))
r3 = int(input('qual o valor da terceira reta: '))
maior = r1

if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('pode formar um triangulo')
    if r1 == r2 and r2 == r3:
        print('triangulo equilatero')
    elif r1 != r2 and r2 != r3 and r1 != r3:
        print('é um triangulo escaleno')
    else:
         print('é um triangulo isoceles')
else:
    print('nao pode formar um triangulo')

     

