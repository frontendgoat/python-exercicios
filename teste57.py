r = int(input('digite um número: '))
s = c = 0
while r != 999:
    s += r 
    c += 1
    r = int(input('digite outro número: '))
print(f'a soma de todos os numeros digitados foram {s}, ao total foram digitados {c} números')
if r == 999:
    print('\n finalizando programa...')