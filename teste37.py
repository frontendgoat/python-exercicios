from random import randint
items = ('pedra' , 'papel', 'tesoura')
cpu = randint(0,2)
print(''' 
digite [0] para jogar pedra
digite [1] para jogar papel
digite [2] para jogar tesoura''')
jogador = int(input('qual a sua jogada?'))

if 0 <= jogador <= 2:
    print('o computador jogou {} '.format(items[cpu]))
    print('você jogou {}'.format(items[jogador]))

    if cpu == 0: # computador joga pedra
        if jogador == 0:
            print('deu empate')
        elif jogador == 1:
            print(' você ganhou!')
        elif jogador == 2:
            print('o computador ganhou')

    elif cpu == 1: # computador joga papel
        if jogador == 0:
            print('computador ganhou')
        elif jogador == 1:
            print('deu empate')
        elif jogador == 2:
            print('voce ganhou!')

    elif cpu == 2: # computador joga tesoura
        if jogador == 0:
         print('voce ganhou!')
        elif jogador == 1:
         print('computador ganhou')
        elif jogador == 2:
         print('deu empate')      
else:
   print('jogada invalida')


    