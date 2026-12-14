numeros = ['zero','um','dois','tres','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','quatorze','quinze','desezeiss','desezete','dezoito','dezenove','dezedeis']

for c in numeros:
    valor = int(input('digite um número: '))
    print (numeros[valor])
    if valor < 0 or valor > 20:
        break
print('finalizando programa...')