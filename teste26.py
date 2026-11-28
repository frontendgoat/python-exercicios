s = float(input('qual o salario do funcionario? R$: '))
au = s + s * 0.15
au2 = s + s * 0.10
if s <= 1250:
    print('o salario aumentado é {}' .format(au)) 
if s > 1250:
     print('o salario aumentado é {}' .format(au2))