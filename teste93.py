from time import sleep

def contador(inic,fim,passo):

    if abs(passo) > abs(inic-fim):
        print('PASSO MAIOR QUE A DIFERENCA ENTRE VALORES')
    else:
        if passo < 0 :
            passo = -passo
        if passo == 0:
            passo = 1

        print('=' * 50)
        if inic < fim: 

            for c in range (inic,fim+1,passo):
                print(c,' ',end='',flush=True)
                sleep(0.5)
            print('FIM')
        else:
            for c in range(inic,fim-1,-passo):
                print(c,' ',end='',flush=True)
                sleep(0.5)
            print('FIM')
        print('=' * 50)

while True:
    while True:
        n = int(input('''[1] para um contagem de 0 a 10 de passo 1
[2] para uma contagem de 10 a 0 de passo -2
[3] para uma contagem personalizada : \n'''))
        
        if n in (1,2,3):
            break
        else:
            print('ERRO VALOR INVÁLIDO')
            print('=' * 20)

    if n == 1:
        contador(0,10,1)
    if n == 2:
        contador(10,0,2)
    if n == 3:
        i = int(input('inicio: '))
        f = int(input('fim: '))
        p = int(input('passo: '))
        contador(i,f,p)

    while True:
        r = input('deseja continuar? [s/n]: ').strip().lower() [:1]
        if r in ('s','n'):
            break
        else:
            print('ERRO VALOR INVÁLIDO')
            print('=' * 20)

    if r == 'n': 
        break
print('FINALIZANDO PROGRAMA...')