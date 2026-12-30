from time import sleep
def contador(i,f,p):
    if p < 0 :
        p = - p
        if p == 0:
            p == 1
    if f > i:
        for c in range(i,f+1,p):
            print(c,' ',end='')
            sleep(0.5)
        print('FIM')

    else:
        for c in range(i,f-1,-p):
            print(c,' ',end='')
            sleep(0.5)
        print('FIM')

    

while True:
    r = int(input('''[1] 0 a 10 de 1 em 1
[2] de 0 a 10 de 2 em 2 
[3] personalizado \n '''))
    if r not in (1,2,3):
        print('ERRO VALOR INVÁLIDO ')
    else:
        break


if r == 1 :
    contador(0,10,1)
elif r == 2 :
    contador(10,0,2)
elif r == 3 :
    i = int(input('início: '))
    f = int(input('fim :'))
    p = int(input('passo: '))
    contador(i,f,p)

