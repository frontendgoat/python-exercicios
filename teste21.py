
km = float(input(' quantos km/h esta o carro?(tendo em vista que a multa é 7 reais por cada km acima do limite): '))
if km > 80:
    multa = float((km - 80) * 7)
    print('a sua multa foi de R$ {:.2f}'.format(multa))
else:
    print('carro dentro do limite de velocidade')
    