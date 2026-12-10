from random import randint
rodada = 0 
while True:
    computador = randint(0,10)
    escolha = int(input('digite 1 para ser par e 2 para impar: '))
    n = int(input('digite um número de 0 a 10: \n'))
    soma = computador + n
    if  n > 10 or n < 0:
        print('valor inválido,tente novamente.')

    if escolha == 1:
        if (soma % 2 ==0):
            print('-='*20)
            print(f'você ganhou ! a soma deu {soma}')
            print('-='*20)
            rodada += 1 
        else:
            print('-='*20)
            print(f'você perdeu, a soma deu {soma}')
            print('-='*20)
            break

    if escolha == 2:
        if (soma % 2 == 0):
            print('-='*20)
            print(f'você perdeu, a soma deu {soma}')
            print('-='*20)
            break
        else:
            print('-='*20)
            print(f'você ganhou ! a somam deu {soma}')
            print('-='*20)
            rodada += 1
print(f'ao total foram {rodada} rodada(s) ganhada(s) por sua parte. ')

