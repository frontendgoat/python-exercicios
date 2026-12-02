#cálculo de desconto de 5% de um produto
price = float(input('what is the price of the item: '))
discount = price * 0.05
total= price - discount
print('congratulations, the item you wish now costs {} with a discount!'.format(total))