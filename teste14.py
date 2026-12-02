#calculo de seno , cosseno e tangente
import math
angulo = float(input('qual e o angulo?'))
seno = math.sin(math.radians(angulo))
cos = math.cos(math.radians(angulo))
tan = math.tan(math.radians(angulo))

print('o seno desse angulo e igual a {:.2f}\n o cosseno desse angulo e igual a {:.2f} \n e a tangente e igual a  {:4.2f} '
      .format(seno,cos,tan)  )