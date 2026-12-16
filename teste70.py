itens = ('Lápis', 1.75,
'Borracha', 2.00,
'Caderno', 15.90,
'Estojo', 25.00,
'Transferidor', 4.20,
'Compasso', 9.99,
'Mochila', 120.32,
'Canetas', 22.30,
'Livro', 34.90)

for c in range (0,len(itens)):
    if c % 2 == 0:
        print(f'{itens[c]:.<30}',end = '')
    else:
        print(f'R${itens[c]:>8.2f}')