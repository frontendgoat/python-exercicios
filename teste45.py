
me = 0
ma = 0
for c in range (1,8):
   i = int(input('qual a idade da  {}a. pessoa'.format(c)))
   if i >= 18:
     ma += 1
   else:
     me += 1
print(f'das idades digitadas {ma} sao maiores de idade e {me} sao menores de idade')
   