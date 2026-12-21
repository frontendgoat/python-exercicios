c = 0
lista = list()

for c in range(0,5):
    lista.append(int(input('digite um número: ')))

    if c == 0: 
        mai = men = lista[c]
    else:
        if lista[c] > mai:
            mai = lista[c]
        if lista[c] < men:
            men = lista[c]


print(f'voce digitou os valores {lista}')
print(f'o maior valor foi {mai}  na posiçao',end = ' ' )
for i , v in enumerate(lista):
    if v == mai:
        print(f'{i}..',end ='')
print()

print(f'o menor valor foi {men} na posicao ' end = ' ')
for i , v in enumerate(lista):
    if v == men:
        print(f'{i}..', end = '')

