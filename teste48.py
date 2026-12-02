p = str(input('digite uma frase: '))
dividido = p.upper().split()
junto = ''.join(dividido)
inverso = ''
for c in range(len(junto)-1,-1,-1):
    inverso += junto[c]
print(f'o inverso da palavra é {inverso}')

if inverso == junto:
    print('é um palíndromo')
else:
    print('não é um palíndromo')