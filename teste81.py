matriz = [[],[],[]]
soma = somaterc = mai2 = 0
for l in range(0,3):
    for c in range(0,3):
        matriz[l].append(int(input('digite um valor: ')))

for l in range(0,3):
    for c in range(0,3):
        print(f' [{matriz[l][c]:^5}]',end =' ')
    
        if matriz[l][c] % 2 == 0:
            soma += matriz[l][c]

        if c == 2 :
            somaterc += matriz[l][c]

        if l == 1 :
            if c == 0:
                mai2 = matriz[l][c]
            else:
                if matriz[l][c] > mai2:
                    mai2 = matriz[l][c]

    print()
print('='* 30)
print(f'{"FINAL":^30}')
print('='* 30)

print(f''' a soma de todos os numeros pares da matriz foi {soma} 
'a soma de todos os itens da terceira coluna foi {somaterc}
o maior valor da segunda linha foi {mai2}''')
                