#identificador de menor e maior peso
ma = 0
me = 0
for c in range(1,6):
    p = int(input(f'digite o peso da {c}.a pessoa'))
    if c == 1:
        ma = p
        me = p 
    else:
        if p > ma:
            ma = p
        if p < me:
            me = p 
print(f'O maior peso foi {ma} e o menor peso foi {me}')