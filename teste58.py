r ='s'
c = 0 
m = 0
v = 0 
while r in ('s','sim'):
    n = int(input('digite um número: '))
    ma = 0
    me = n
    if n > ma:
        ma = n 
    elif n < me:
        me = n 
    v += n   
    c += 1 
    r = str(input('deseja continuar? [n /s ]')).lower()  
m = v/c
print(f'''a soma de todos os valores digitados foi {v} 
a quantidade de valores digitados foi {c} 
o menor valor digitado foi {me} 
o maior valor digitado foi {ma}
e a média foi {m} ''')


