expr = str(input('digite uma expressão: '))
lista = []
for simb in expr:
    if simb == '(':
        lista.append(simb)

    elif simb == ')':
        if len(lista) > 0:
            lista.pop()
        else:
            lista.append(simb)

if len(lista) == 0:
    print('sua expressão foi válida')
else:
    print('sua expressão não foi válida')
    