def leiaint(msg):
    valor = 0
    
    while True:
        n = str(input(msg)).strip()
        if n.isnumeric():
            valor = int(n)
            break
        else:
            print('\033[1;31mERRO. DIGITE UM VALOR VÁLIDO\033[m')
    return valor



num = leiaint('digite um número: ')
print('-'*30)
print(f' Você digitou o valor {num} ')