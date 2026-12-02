#teste de manipulacao de cadeia de caracteres
nome = input(' digite seu nome')
es = len(nome) - nome.count(' ')
d = nome.split()

print(nome.upper())
print(nome.lower())
print('a quantidade de letras sem espaco e {}'.format(es))
print(d [0])
