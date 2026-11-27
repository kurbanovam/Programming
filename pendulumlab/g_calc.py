#!/usr/bin/python3
import numpy as np

l=0.998    # rod length, m
m_rod=1021.8    #rod mass, g
m_pr=74.9    #prism mass, g
n=16    #number of oscillations

data=np.loadtxt("data.txt")
a=data[:, 0]/1000
xc=(data[:, 1] - (502 - data[:, 0])) / 1000
t= data[:, 2]
T=t/n

g=4*np.pi**2 * (1**2 / 12+a**2) / (T**2 * (1+m_pr / m_rod)* xc)

for i in range(len(a)):
    print(i+1, round(a[i], 3), round(T[i], 4), round(g[i],2))

g_mean=np.mean(g)
sigma=np.std(g, ddof=1) / np.sqrt(len(g))
print("g=", round(g_mean, 2), "+-" , round(sigma, 2), "m/s^2")
