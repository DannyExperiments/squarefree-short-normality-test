from math import cos, sin, pi
from itertools import product
subtitle='Squarefree normality'
title='A proper incidence set rounds up'
formula='Four weights of 3/4'
alt='Height is the fractional exponent on a coordinate touched by one, two, three or four generators. The orange segment reaches the least allowed integer. The common coordinate requires only three copies.'
notes=['Height is the fractional exponent on a', 'coordinate touched by one, two, three or four', 'generators. The orange segment reaches the least', 'allowed integer. The common coordinate requires', 'only three copies.']
lines=[]
dots=[]
labels=[]
for i in range(1,5):
    x=(i-2.5)*.66
    h=.75*i*.54-.8
    z=min(i,3)*.54-.8
    lines.append(('curve',[(x,0,-.8),(x,0,h)]))
    if h<z:lines.append(('tangent',[(x,0,h),(x,0,z)]))
    dots.extend([('open',(x,0,h)),('focus',(x,0,z))])
    labels.append((str(i),(x,0,-.8),-5,4))
