# -*- coding: utf-8 -*-
"""
Created on Sun Nov  2 01:01:34 2025

@author: trefr
"""

import numpy                       #here we load numpy
from matplotlib import pyplot      #here we load matplotlib
import time, sys

L = 2  #length of 1D
nx = 41 #length of number of cells
dx = L / (nx-1) #length of each cell

nt = 25 #number of time steps
dt = .025 #number of indivdual time steps
c = 1 #wave speed

u = numpy.ones(nx)      #numpy function ones()
u[int(.5 / dx):int(1 / dx + 1)] = 2  #setting u = 2 between 0.5 and 1 as per our I.C.s
print(u)

pyplot.plot(numpy.linspace(0, 2, nx), u);



x=1
t = 0
utemp = numpy.ones(nx) * u.copy()
while t < nt:
    utemp = u.copy()
    x = 0
    while x < (nx-1):
        u[x] = utemp[x] - c*(dt/dx)*(utemp[x] - utemp[x - 1])
        x=x + 1
    t = t + 1
    
    

    
    
    


print(t)    
print(utemp)   
pyplot.plot(numpy.linspace(0, 2, nx), utemp);