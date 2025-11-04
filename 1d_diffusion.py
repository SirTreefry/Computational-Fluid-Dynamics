# -*- coding: utf-8 -*-
"""
Created on Sun Nov  2 22:37:35 2025

@author: trefr
"""

#linear diffusion 1D
import numpy                       #here we load numpy
from matplotlib import pyplot      #here we load matplotlib
import time, sys

L = 2  #length of 1D
nx = 41 #length of number of cells
dx = L / (nx-1) #length of each cell

nt = 20 #number of time steps
sigma = .2 #sigma parameter code in later
nu = 0.3
dt = sigma * dx**2 / nu #number of indivdual time steps via nu and sigma 




u = numpy.ones(nx)      #numpy function ones()
u[int(.5 / dx):int(1 / dx + 1)] = 2  #setting u = 2 between 0.5 and 1 as per our I.C.s
print(u)

x=1
t = 0
utemp = numpy.ones(nx) * u.copy()
while t < nt:
    utemp = u.copy()
    x = 0
    while x < (nx-1):
        u[x] = utemp[x] + nu*(dt/(dx**2))*(utemp[x + 1]-2*utemp[x] - utemp[x - 1])
        x=x + 1
    t = t + 1
    
print(t)    
print(utemp)   
pyplot.plot(numpy.linspace(0, 2, nx), utemp);
