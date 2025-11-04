# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 23:26:05 2025

@author: trefr
"""
from mpl_toolkits.mplot3d import Axes3D
import numpy  as numpy                     #here we load numpy
from matplotlib import pyplot ,cm     #here we load matplotlib
import time, sys


L = 2  #length of 1D
nx = 41 #length of number of cells
dx = L / (nx-1) #length of each cell
c = 1
nt = 100 #number of time steps
sigma = .2 #sigma parameter code in later
nu = 0.3
dt = sigma * dx**2 / nu #number of indivdual time steps via nu and sigma 
x = numpy.linspace(0, 2, nx)
y = numpy.linspace(0, 2, nx)




u = numpy.ones((nx, nx))  # 2D array based on x y

i = 0
for i in range(nx - 1):
    u[0, i] = u[0, i] * 2
    u[1, i] = u[1, i] * 2
    
print(u)

x=1
t = 0
utemp = u.copy()
while t < nt:
    utemp = u.copy()
    x = 1
    y = 1
    for x in range(nx-1):
        for y in range(nx - 1):
            u[x,y] = utemp[x,y] - c*(dt/dx)*(utemp[x,y] - utemp[x - 1,y]) - c*(dt/dx)*(utemp[x,y] - utemp[x,y-1])
            u[0, :] = 1
            u[-1, :] = 1
            u[:, 0] = 1
            u[:, -1] = 1
                   
                   
    t = t + 1
    
print(utemp)   
pyplot.plot(numpy.linspace(0, 2*numpy.pi, nx), utemp);

fig = pyplot.figure(figsize=(11, 7), dpi=100)
ax = fig.add_subplot(111, projection='3d')
X, Y = numpy.meshgrid(numpy.linspace(0, 2, nx), numpy.linspace(0, 2, nx))  
surf2 = ax.plot_surface(X, Y, u[:], cmap=cm.viridis)


