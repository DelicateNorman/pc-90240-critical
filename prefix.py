"""Adverse finite-rank perturbations of the infinite unilateral shift."""
import numpy as np
from scipy.special import gammainc
from scipy.linalg import null_space
if not __debug__:raise ValueError('enable assertions')
rng=np.random.default_rng(28147)
def unitary(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(x)[0]
def columns(n,r):
    # The hole can have energy and variance but has zero lowering mean by parity.
    h=np.zeros(n,complex)
    h[::2]=unitary((n+1)//2)[:,0]
    h[0]+=r
    h/=np.linalg.norm(h)
    other=null_space(h.conj()[None,:])@unitary(n-1)
    return np.column_stack((h,other))

def test(T,rad,wrong=False):
    n=len(T)
    ext=np.eye(n+5,dtype=complex)
    ext[:n,:n]=T
    h=ext[:,0]
    F=ext[:,1:]
    a=np.diag(np.sqrt(np.arange(1,n+5)),1)
    assert np.linalg.norm(ext.conj().T@ext-np.eye(n+5))<1e-11
    assert abs(h.conj()@a@h)<1e-12
    V=np.linalg.norm(a@h)**2
    i=np.arange(n+2)
    E=np.sum(abs(a@F[:,i])**2,axis=0)
    B=abs(h.conj()@a.T@F[:,i])**2
    assert abs(sum(B)-V)<2e-12
    prefix=np.cumsum(E-i-1)
    assert min(prefix)+V>-2e-12
    w=1-np.sqrt((i+1)/(i+2))
    d=(np.sqrt(i+2)-np.sqrt(i+1))**2
    direct=np.sum(abs(a.T@F[:,i]-F[:,i+1]*np.sqrt(i+1))**2,axis=0)
    assert min(direct-d-w*(E-i-1)-(1-w)*B)>-2e-12
    p=gammainc(i+1,rad**2)
    assert p@(direct-d)+w[0]*V>=(1-w[0])*(p@B)-1e-11
    if wrong:assert prefix[0]<-.5 and V>1
    return sum(direct-d),V

assert abs(test(np.eye(8),3)[0])<1e-14
assert test(np.eye(6)[:,[2,0,1,3,4,5]],1.1,True)[0]>0
phase=np.diag([1,1,1j,1])
gap,v=test(phase,2)
assert gap>0 and v==0
runs=0
for n in [3,5,8,17]:
    for j in range(24):
        T=columns(n,j/8)
        for R in [.25,1,2.,7.,20.]:
            gap,v=test(T,R)
            assert gap>=(np.sqrt(2)-1)*v-1e-10
            runs+=1
for a in [np.eye(6)[:,[1,1,0,3,4,5]],unitary(6)]:
    try:test(a,1.)
    except AssertionError:continue
    raise RuntimeError('inadequate isometry or noncentered hole accepted')
print(runs,'finite-rank/radius tests; strict phase and displaced occupation controls OK')
