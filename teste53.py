n = int(input('digite um valor: '))
m = n 
f = 1
while m > 0:
    print(f' {m} ', end = '')
    print ('x' if m > 1 else '=', end ='' )
    f = f * m 
    m = m - 1 
print(f' {f}')
