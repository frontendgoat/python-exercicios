lista =[1,2,3,4]
c = 1
s = Caro = pedido =tot_itens = 0

print('=' *50)
print(f'{"LANCHOBIMAS":^50}')
print('=' *50)

while True:
    while pedido not in lista:
        pedido = int(input(''' [1] Hamburguer ----- 18.50
    [2] Batata Frita ------ 12.50
    [3] Refrigerante -------- 6.50
    [4] suco natural ----- 8.00 \n'''))
        
    if pedido == 1:
        preco = 18.50
    elif pedido == 2 :
        preco = 12.50
    elif pedido == 3:
        preco = 6.50
    elif pedido == 4:
        preco = 8.00
    print('='*20)

    quant = 0
    while quant <= 0:
        quant = int(input('qual a quantidade? '))
    tot = preco * quant
    s += tot
    tot_itens += quant
    print('='*20)

    if c == 1 :
        Caro = preco
    elif preco > Caro:
        Caro = preco

    r = ' '
    while r not in 'sn':
        r = str(input('deseja mais alguma coisa? [s/n] \n ')).strip().lower() [0]
    if r in 'n':
        break
    c += 1
    pedido = 0

print(f''' no total foram {tot_itens} itens
o total deu {s}
 o valor do produto mais caro foi R${Caro}
 ''')

print('=' *50)
print(f'{"LANCHOBIMAS":^50}')
print('=' *50)

