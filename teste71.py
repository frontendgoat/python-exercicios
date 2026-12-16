p = ('aprender', 'programar', 'linguagem', 'python',
'curso', 'gratis', 'estudar', 'praticar',
'trabalhar', 'mercado', 'programador', 'futuro')

for pos in p:
    print(f' \n na palavra {pos} temos:', end = ' ')
    for letra in pos:
        if letra.lower() in 'aeiou':
            print(letra, end= ' ')