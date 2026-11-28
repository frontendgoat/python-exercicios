n1 = float(input('digite a primeira nota:'))
n2 = float(input('digite a segunda nota:'))
m = (n1 + n2) / 2

if m < 6:
    print('esta de recuperacao:')
elif m == 6:
    print('passou raspando')
else:
    print('passou dboa')

