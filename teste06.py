#cálculo de litros de tinta para pintar uma parede
h = float(input('what is the height of the wall IN METERS you wish to paint? '))
w = float(input('what is the width IN METERS of that same wall? '))
area = h * w 
paint = area / 2 

print ('the wall has {} square meters, wich means that it will be needed {} liters of paint, taking in consideration every liter takes 2 square meters.'.format(area,paint))
