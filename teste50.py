exo = str(input('qual o sexo dessa pessoa? [m/f]: ')).strip().upper()[0]
while sexo not in 'MF':
    print('dados inválidos.')
    sexo = str(input('qual o sexo dessa pessoa? [m/f]: ')).upper().strip()[0]
print('cadastrado!')