lista = list()
for c in range (0,5):
    n = int(input('digite um número:'))

    if c == 0 or n > lista[-1]:
        lista.append(n)
        print('adicionado na última posição')

    else:
        cont = 0
        while True:
            if n <= lista[cont]:
                lista.insert(cont,n)
                print(f'adicionado na posição {cont}')
                break

            cont += 1

print(f'a lista ficou {lista}')
