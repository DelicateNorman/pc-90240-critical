"""Independent two-mode position checks, including a complex non-vacuum input."""
from math import pi,sqrt,comb
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import eval_genlaguerre
from math import factorial
if not __debug__:raise ValueError('enable assertions')
def polys(x,n):
    rows=[np.ones_like(x)]
    for i in range(n-1):
        y=sqrt(2/(i+1))*x*rows[-1]
        if i:y-=sqrt(i/(i+1))*rows[-2]
        rows.append(y)
    return np.array(rows)
def compare(beta):
    alpha=sqrt(1+beta**2)
    A=np.array([[alpha,beta],[beta,alpha]])
    inv=np.linalg.inv(A)
    c=np.array([1,.7j,.4,-.21+.14j,.1j])
    c/=np.linalg.norm(c)
    q,t=1/alpha,beta/alpha
    J=58
    nf=len(c)+J
    theory=np.zeros((nf,J),complex)
    for n in range(len(c)):
        for j in range(J):theory[n+j,j]=c[n]*q**(n+1)*t**j*sqrt(comb(n+j,j))
    # Project the transformed wavefunction directly by Gauss-Hermite.
    x,w=hermgauss(73)
    W=np.outer(w,w).ravel()/pi
    grid=np.array(np.meshgrid(x,x,indexing='ij')).reshape(2,-1)
    b=(np.eye(2)+inv.T@inv)/2
    C=np.linalg.inv(np.linalg.cholesky(b).T)
    p=C@grid
    val=c@polys((inv@p)[0],len(c))
    coeffs=(polys(p[0],nf)*(W*val))@polys(p[1],J).T*np.linalg.det(C)
    diff=np.max(abs(coeffs-theory))
    assert diff<2e-12
    # First oscillator energy
    E=np.dot(abs(c)**2,2*np.arange(len(c))+1)
    out=np.dot((abs(coeffs)**2).sum(1),2*np.arange(nf)+1)
    assert abs(out-(alpha**2*E+beta**2))<1e-12

    error=0
    for z in [1.1+.6j,-.3+.1j,-1.4j]:
        # output expectation via position quadrature, input via number matrix elements
        shift=np.array([sqrt(2)*z.real,0])[:,None]
        v=A@grid
        f=c@polys((inv@(v+.5*shift))[0],len(c))
        g=c@polys((inv@(v-.5*shift))[0],len(c))
        obs=W@(np.conj(f)*g*np.exp(1j*sqrt(2)*z.imag*v[0]))*np.exp(-np.linalg.norm(inv@shift)**2/4)
        y=alpha*z
        def elem(i,j):
            if i<j:return (-1)**(i-j)*np.conj(elem(j,i))
            return y**(i-j)*sqrt(factorial(j)/factorial(i))*np.exp(-abs(y)**2/2)*eval_genlaguerre(j,i-j,abs(y)**2)
        ref=sum(c[i].conjugate()*c[j]*elem(i,j) for i in range(len(c)) for j in range(len(c)))*np.exp(-abs(beta*z)**2/2)
        error=max(error,abs(obs-ref))
    assert error<1e-12
    assert np.max(abs(coeffs[:,1]+theory[:,1]))>.2*t
    print('lift beta=%.5f coefficients %.2g energy %.2g characteristic %.2g'%(beta,diff,abs(out-(alpha**2*E+beta**2)),error))
if __name__=='__main__':
    for u in (.75,.31,.01,.0001):compare(u)
