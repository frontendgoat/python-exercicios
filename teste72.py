maior = menor = spos = bpos  = 0
lista = list()
for cont1 in range(0,5):
    lista.append(int(input('digite um número: ')))
print('=' * 20)
for pos , v in enumerate(lista):
    if pos == 0:
        maior = v
        menor = v
        spos = pos
        bpos = pos
    else:
        if v > maior:
            maior = v
            bpos = pos
        elif v < menor:
            menor = v
            spos = pos
print(f'voce digitou os valores {lista}')
print('=' * 20)
print(f'o maior valor foi {maior} na posicao {bpos}  \no menor valor foi {menor} na posicao {spos}')