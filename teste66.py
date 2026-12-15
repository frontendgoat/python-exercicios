numeros = ('zero','um','dois','tres','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','quatorze','quinze','desezeiss','desezete','dezoito','dezenove','dezedeis')

while True:
    n = int(input('digite um número: '))
    if 0 <= n <= 20:
        break
    print('tente novamente. ')
print(numeros[n])
