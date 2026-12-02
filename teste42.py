s = 0
for c in range(1,7):
   n = int(input('digite o {}o. número:'.format(c)))
   if (n % 2 == 0):
         s += n 
print(f'a soma dos numeros pares que foram digitados é {s}')