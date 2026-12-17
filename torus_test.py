"""Zak phase, angular frequencies, and shape tests. Numerical diagnostics only."""
import numpy as np
from math import sqrt,pi
from fibres import square,tri,skew
if not __debug__:raise ValueError('enable assertions')
J=np.array([[0.,1.],[1.,0.]])
def check(a,b):
    T=np.array([[a.real,b.real],[a.imag,b.imag]])/sqrt(pi)
    B=J@T@J/sqrt(2*pi)
    # circularly symmetric vacuum pulled to square coordinates with T^T T metric
    G=T.T@T
    nu=(1+1j*G[0,1])/G[1,1]
    def u(x,y):
        f=sum(np.exp(-pi*nu*(x+j)**2+2j*pi*j*y) for j in range(-12,13))
        return f*(2*nu.real)**.25
    def winding(x,y):
        v=u(x,y)
        return np.angle(np.roll(v,-1)/v).sum()/(2*pi)
    t=np.arange(2048)*2*pi/2048
    circle=.035*B.T@np.array([np.cos(t),np.sin(t)])
    charge=winding(.5+circle[0],.5+circle[1])
    assert abs(charge+1)<1e-12
    s=np.arange(144)/144
    x,y=s[:,None],s[None,:]
    f=abs(u(x,y))**2
    n=np.arange(-13,14)
    j,k=np.meshgrid(n,n)
    z=j*a+k*b
    r=(-1.)**(j*k)*np.exp(-abs(z)**2/2)
    freq=sqrt(2)*np.array([z.imag,z.real])
    at=r*(-1.)**(j+k)
    H=-np.einsum('ij,aij,bij->ab',at,freq,freq)
    assert abs(at.sum())<2e-13 and H[0,0]>0 and np.max(abs(H-np.eye(2)*H[0,0]))<1e-10

    fhat=np.fft.fft2(f)/f.size
    d=np.max(abs(fhat[k,j]-r))
    assert d<1e-12
    assert np.max(abs(fhat[k,j]-abs(r)))>1e-3
    # loop in X gauge: add the phase 2*pi*y compensating for the seam.
    for Y in [.21,.43,.57,.89]:
        X=np.linspace(0,1,4033)
        phase=np.unwrap(np.angle(u(X,Y)))
        assert abs(abs(np.angle(np.exp(1j*(phase[-1]-phase[0]))))-2*pi*min(Y,1-Y))<1e-10
    print('Zak: charge %.5g Fourier mismatch %.2g isotropic coefficient %.9g'%(charge,d,H[0,0]/2))
for basis in [square,tri,skew]:check(*basis)
