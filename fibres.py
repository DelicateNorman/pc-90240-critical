"""Diagnostic only: rational flux matrix fibres, no asymptotic assumption."""
import numpy as np
from math import pi,sqrt,log
def fibre(n,shape,ph=(.3,.7),m=7,wrong=False):
    a,b=shape
    g=np.zeros((n,n),complex)
    y=g.copy()
    r=np.arange(n)
    for j in range(-m,m+1):
        for k in range(-m,m+1):
            z=j*a+k*b
            weight=(-1)**(j*k)*np.exp(-abs(z)**2*(1+(0 if wrong else 1/n))/2)
            u=np.exp(1j*((np.array(ph)@[j,k])+pi*j*(2*r-k))/n)
            g[r,(r-k)%n]+=weight*u
            y[r,(r-k)%n]+=sqrt(1+1/n)*z*weight*u
    return g,y
def cost(n,shape,ph=(.3,.7)):
    G,Y=fibre(n,shape,ph)
    assert np.max(abs(G-G.conj().T))<1e-12
    d,U=np.linalg.eigh(G)
    assert d[0]>0
    y=abs(U.conj().T@Y@U)**2
    l,r=d[:,None],d[None,:]
    a=(y/(r*(np.sqrt(l)+np.sqrt(r))**2)).sum()/n
    b=(y/(4*r**2)).sum()/n
    c=(y*abs(l-r)/r**3).sum()/n
    return [a,a-log(n)/4,a-b,c,n*d[0]]
square=[sqrt(pi),1j*sqrt(pi)]
a=sqrt(2*pi/sqrt(3))
tri=[a,a*np.exp(1j*pi/3)]
skew=[1.1,.35+1j*pi/1.1]

if __name__=='__main__':
    for label,shape in [('square',square),('triangle',tri),('oblique',skew)]:
        print(label,'n, cost, minus log/4, vs commuting, error majorant, scaled min eig')
        for n in (8,16,32,64,128,256,512):
            a=cost(n,shape)
            print('%3d'%n,' '.join('% .8f'%x for x in a),flush=True)
