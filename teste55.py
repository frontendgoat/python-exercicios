p1 = int(input('digite o primeiro termo da sua PA: '))
r = int(input('digite a razao da sua PA: '))
c = 1
ut = p1
m = 10
while c <= m:
    print(ut,end = '')  
    print(' -> ' if c < 10 else ' ',end ='') 
    ut += r
    c += 1 
m = int(input('\n quer mostrar mais quantos termos ? '))
while m != 0:
    i = 1
    while i <= m:
        print(ut,end = '')  
        print(' -> ' if i < m else ' ',end ='') 
        ut += r
        i += 1
    m = int(input('\n quer mostrar mais quantos termos ? '))

print('finalizando programa...')