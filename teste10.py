#calculo de taxa de um carro alugado
d = int(input('ficou quantos dias com o carro?'))
km = float(input('rodou quantos km com ele?'))
pagar = (d * 60) + (km * 0.15)
print('esta devendo R$ {}'.format(pagar))
