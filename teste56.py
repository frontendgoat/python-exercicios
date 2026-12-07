#sequencia de fibonacci
n = int(input('ate qual termo deseja ver a sequencia de fibonnaci?'))
c = 2
x = 0
y = 1
print(x,' ',y,end='')
while c < n:
    z = x + y
    print(' ',z,end ='')
    x = y
    y = z
    c += 1

