n = int(input('digite um número: '))
div = 0
for c in range(1,n + 1):
    if n % c == 0:
        print(f'\033[34m{c}\033[0m',end =' ') 
        div += 1    
    else:
         print(c, end = ' ')
if div > 2:
     print(f'\nem azul está marcado {div} divisores desse número. \n ESSE NÚMERO NÃO É PRIMO')
else:
     print(f'\nem azul está marcado {div} divisores desse número. \n ESSE  É PRIMO')