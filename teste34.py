w = float(input('qual o seu peso?'))
h = float(input('qual a sua altura?'))
imc = w / (h ** 2)

if imc < 18.5:
    print('imc abaixo do peso: {:.2f}'.format(imc))
elif 18.5 <= imc < 25:
    print('imc peso ideal: {:.2f}'.format(imc))
elif 25 <= imc < 30:
    print('imc sobrepeso: {:.2f}'.format(imc))
elif 30 <= imc < 40:
    print('imc obesidade mórbida {:.2f}'.format(imc))
