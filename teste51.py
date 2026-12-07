from random import randint
print('''sou o seu computador...
acabei de pensar em um numero de 0 A 10''')
c = 0
comp = randint(0,10)
acertou = False
while not acertou:
    n = int(input('digite um valor:'))
    if n > comp:
      print('quase... menos. tente novamente')
    elif n < comp:
       print('qase.. mais. tente novamente')
    elif n == comp:
        acertou = True
    c += 1 
print(f'voce acertou em {c} tentativas!')