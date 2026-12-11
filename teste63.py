s = barato = Caro = menor = 0
c = 1
while True:
    nome = str(input('qual o nome do produto?: ')).strip()
    preco = float(input('qual o preço do produto?: '))
    while preco < 0:
        print('\n valor inválido,tente novamente.')
        preco = float(input('qual o preço do produto?: '))
    s += preco
    if c == 1:
        barato = nome
        menor = preco
    elif preco < menor:
        barato = nome
        menor = preco
    
    if preco > 1000:
        Caro += 1
    c += 1
    r = str(input('deseja finalizar? [s/n]')).strip().lower() [0]
    while r not in 'sn':
        r = str(input('deseja finalizar? [s/n]')).strip().lower() [0]
    if r == 's':
        break
print(f'''a soma dos valores foi R${s:.2f}
 a quantidade de produtos acima de R$100 foi {Caro}
o nome do produto mais barato foi{barato}''')