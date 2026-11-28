vc = float(input('qual o valor da casa?'))
s = float(input('qual o seu salario'))
a = int(input('em quantos anos pretende pagar?'))
e = vc / (a * 12) 

if e > s * 0.3:
    print('seu emprestimo nao foi autorizado, e sua prestacao mensal deu {:.2f}'.format(e))
else:
    print('voce foi aprovado com a prestacao de {:.2f}'.format(e))