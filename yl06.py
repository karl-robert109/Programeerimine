# Karl-Robert 02.12.26

import math
import turtle


tous = 15
maa = 140
nurk = math.atan(tous/maa) * (180/math.pi)
prots = int((nurk / maa)*100)
turtle.lt(nurk)
turtle.fd(maa*2)


print(prots)