
price = float(input('digite o preco do produto: '))
c = int(input('''  digite "1" se quiser pagar a vista 
 digite "2" se deseja pagar a vista no cartão
 digite "3" se deseja pagar em 2x no cartão 
 digite "4" se deseja pagar 3x ou mais no cartão.'''))
if c ==  1:
    d = price - price * 0.10
    print('o valor do produto a vista ficou ' 
    '{:.2f} com 10% de desconto'.format(d))

elif c == 2:
    d = price - price * 0.05
    print('o valor do seu produto ficou ' 
     '{:.2f} com 5% de desconto'.format(d)) 
         
elif c == 3:
     print('o preço do seu produto se manteve {:.2f}'.format(price))

elif c == 4:
    d = price + price * 0.20
    print('O preço do produto com aumento de 20% '
     'ficou {:.2f}'.format(d)) 
    
else:
    print('Essa não é uma opçao válida, por favor tente novamente.')
