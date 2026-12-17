"""Check orientations of the core identities on asymmetric finite-rank perturbations."""
import numpy as np
from scipy.special import gammaln
if not __debug__: raise ValueError('enable assertions')
rng=np.random.default_rng(794)
N=97
a=np.diag(np.sqrt(np.arange(1,N)),1)
P=np.arange(N)
s=np.diag(np.ones(N-1),-1).astype(complex)
u=np.eye(N,dtype=complex)
u[:6,:6]=np.linalg.qr(rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)))[0]
T=u@s
h=u[:,0]
def vac(z):
    return np.exp(-abs(z)**2/2-.5*gammaln(1+P))*z**P
def column(z):
    g=vac(z)
    M=[g]
    for j in range(1,12):M.append((a.T@M[-1]-z.conjugate()*M[-1])/np.sqrt(j))
    return np.array(M).conj()
def f(z):return column(z)@T@vac(z)
for z in [.31+.22j,1.8-.9j,-.22-1.3j]:
    m=column(z)
    k=1e-5
    x=(f(z+k)-f(z-k))/(2*k)
    y=(f(z+1j*k)-f(z-1j*k))/(2*k)
    v=vac(z)
    assert np.linalg.norm((x-1j*y)/2-m@(T@a.T-a.T@T)@v)<1e-8
    assert np.linalg.norm((x+1j*y)/2-m@(a@T-T@a)@v)<1e-8
    assert np.linalg.norm(((x+1j*y)/2)[:-1]-np.sqrt(np.arange(1,len(m)))*f(z)[1:])<1e-8
    assert abs(np.linalg.norm(v)**2-np.linalg.norm(T.conj().T@v)**2-abs(np.vdot(h,v))**2)<1e-10

for R in [4.,5.]:
    t=np.arange(300)*2*np.pi/300
    w=np.column_stack([vac(R*np.exp(1j*b)) for b in t])
    q=np.sum(w.conj()*(T@w),axis=0)
    d=np.angle(np.roll(q,-1)/q).sum()/(2*np.pi)
    assert min(abs(q))>.95 and abs(d+1)<1e-10
    print('perturbed shift circle',R,'min modulus',min(abs(q)),'winding',d)
print('three complex probes: coherent derivatives and rank-one deficit OK')
