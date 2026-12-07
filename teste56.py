#sequencia de fibonacci
n = int(input('ate qual termo deseja ver a sequencia de fibonnaci?'))
c = 0
x = 0
y = 1
print(x,' ',y,end='')
while c < n - 2 :
    z = x + y
    print(' ',z,end ='')
    x = y
    y = z
    c += 1

