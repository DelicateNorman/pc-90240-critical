"""Direct finite coherent columns; checks formula conventions, not lattice limits."""
import numpy as np
from scipy.linalg import solve_sylvester
from fibres import square,tri,skew
if not __debug__:raise ValueError("enable assertions")
def check(basis,eps):
    p=np.array([(i,j) for i in range(-3,4) for j in range(-3,4)])
    z=p@basis
    a=np.sqrt(1+eps)*z
    signs=(-1.)**(p[:,0]*p[:,1])
    def wave(v):
        w=[np.exp(-np.abs(v)**2/2)]
        for i in range(1,512):
            w.append(w[-1]*v/np.sqrt(i))
        return np.array(w)
    S=wave(a)*signs
    G=S.conj().T@S
    # product of untwisted critical Gram and excess Gram
    A=wave(z)*signs
    C=wave(np.sqrt(eps)*z)
    gram=(A.conj().T@A)*(C.conj().T@C)
    err=np.max(abs(G-gram))
    assert err<2e-13 and np.max(abs(G-gram.conj()))>1e-4
    d,U=np.linalg.eigh(G)
    root=(U*np.sqrt(d))@U.conj().T
    inv=(U/np.sqrt(d))@U.conj().T
    B=S@inv
    assert np.max(abs(B.conj().T@B-np.eye(len(z))))<2e-12
    # inspect every column, centering the annihilation operator at the corresponding shift
    direct=np.zeros_like(S,dtype=complex)
    direct[:-1]=np.sqrt(np.arange(1,len(S)))[:,None]*B[1:]
    direct-=a*B
    Y=G*(a[:,None]-a[None,:])
    X=solve_sylvester(root,root,Y)
    gap=np.max(abs(direct+B@X@inv))
    assert gap<8e-12
    print('finite patch eps %.6g Gram %.2g response %.2g'%(eps,err,gap))

for b in [square,tri,skew]:
    for e in [.5,.01,np.sqrt(2)/11]:check(b,e)
