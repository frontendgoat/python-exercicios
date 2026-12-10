while True:
    n = int(input('digite um número do qual deseja saber a tabuada: '))
    if n < 0:
        print('número inválido.')
        break 
    for c in range (1,11):
        tabuada = n * c
        print (f'{n} x {c} = {tabuada}')
        c += 1
print('finalizando programa...')
