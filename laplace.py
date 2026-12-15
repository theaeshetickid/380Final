# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 12:14:46 2026

@author: talal
"""

from matplotlib import pyplot as plt
import numpy as np

def Laplace(y,x):
    return (((deltay**2)  * (V[y][x+1] + V[y][x-1])) + ((deltax**2)  * (V[y+1][x] + V[y-1][x])))/(2 * ((deltax**2) + (deltay**2)))  
    #equation from https://drzgan.github.io/Python_CFD/13.%202D%20Laplace%20equation.html 

#Uncheck stuff for whichever problems you need. The ones with "and" must be unchecked when doing either Case 1 or 2
tolerance = 1e-3

#Problem 1 and 2
#size = 80
#x = np.linspace(0, 4, size)
#y = np.linspace(0, 2, size)


#Problem 3
size = 80
x = np.arange(0,8, 0.1)
y = np.arange(0,8, 0.1)
print(len(x))


X,Y = np.meshgrid(x,y)
V = np.zeros((size,size))
v = 1
t = 0
a = x[-1] - x[0]
b = y[-1] - y[0]

#Problem 1
#V[79, :] = v

#Problem 2
#V[0, :] = (np.cos( (np.pi * x) / a ))**2
#V[-1, :] = -(np.sin( (np.pi * x) / a ))**2
#V[:, 0] = 0
#V[:, -1] = 0

#Problem 1 and 2
#deltax = (a)/size
#deltay = (b)/size

#Problem 3
V[10:-10, 20] = v
V[10:-10:, -20] = -v
V[0, :] = 0
V[-1, :] = 0
V[:, 0] = 0
V[:, -1] = 0
deltax = 0.1
deltay = 0.1

while t < 10000:
    Vold = V.copy()
    for xx in range(1, len(x)-1):
        for yy in range(1, len(y) -1):
            L = Laplace(yy,xx)
            V[yy][xx] = L
    #Case 3 Boundry Conditions
    V[10:-10, 20] = v
    V[10:-10:, -20] = -v
    V[0, :] = 0
    V[-1, :] = 0
    V[:, 0] = 0
    V[:, -1] = 0
    if np.max(abs(Vold - V)) < tolerance: 
        break 
    t += 1
    
#Problem 1 and 2
#plt.contourf(X, Y, V)
#plt.colorbar()
#plt.xlabel("Position (m) x")
#plt.ylabel("Position (m) y")
#plt.title("Voltage vs Position")

#Problem 3
fig, ax = plt.subplots(subplot_kw={"projection": "3d"}, figsize=(9,7))
ax.plot_surface(X, Y, V)
ax.set_xlabel("Position (m) x")
ax.set_ylabel("Position (m) y")
ax.set_zlabel("Voltage (V)")


plt.title("Voltage vs Position")
plt.show()
