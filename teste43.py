pt = int(input('qual o primeiro termo da sua PA'))
r = int(input('qual a razao da sua PA'))
décimo = pt + (10 - 1) * r
for c in range(pt ,décimo + 1 , r ):
    print(c,end = '-=-')