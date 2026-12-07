r ='s'
c = m = v = 0
while r in 's':
    n = int(input('digite um número: '))
    c += 1 
    if c == 1: 
        ma = me = n  
    if n > ma:
        ma = n 
    elif n < me:
        me = n 
    v += n   
    r = str(input('deseja continuar? [n /s ]')).lower().strip()[0]
m = v/c
print(f'''a soma de todos os valores digitados foi {v} 
a quantidade de valores digitados foi {c} 
o menor valor digitado foi {me} 
o maior valor digitado foi {ma}
e a média foi {m:.2f} ''')


