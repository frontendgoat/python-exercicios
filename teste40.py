s = 0
for c in range (1,501):
    print(c)
    if (c % 3 == 0):
        s += c
print('a soma de todos os valores impares múltiplos de 3 entre 1 e 500 é {}'.format(s))