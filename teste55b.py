p = int(input('digite o primeiro termo da sua PA: '))
r = int(input('digite a razao da sua PA: '))
m = int(input('digite quantos termos quer: '))
termo = p 
mais = m 
while mais != 0:
    c = 1
    while c <= mais:
        print(termo,end = '')
        print( '-> ' if c < m else '',end = '')
        termo += r
        c += 1
    mais =(int(input('\n quantos termos a mais deseja? ')))
print('finalizando programa...')