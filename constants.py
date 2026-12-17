"""Outward ball checks of the limiting constants; this gives no finite epsilon cutoff."""
from flint import arb as R,acb as C,ctx
if not __debug__:raise ValueError('enable assertions')
ctx.prec=384
pi=R.pi()
def core(J):
    b=R(1)
    v=R.const_euler()/4+3-2*R(2).sqrt()-R(1)/4
    for j in range(1,J+1):
        b*=(R(3)/2-j)/j
        if j>=3:v-=2*b*(R(j-1).zeta()-1)
    tail=2*R(2)**(-J)*(1+R(2)/(J-1))
    return v+(-tail).union(tail)
def shape(z,n=22):
    y=z.imag
    q=(-2*pi*y).exp()
    assert q<R(1)/200
    v=y.log()-pi*y/3
    for m in range(1,n+1):
        v-=4*sum(R(1)/k for k in range(1,m+1) if m%k==0)*q**m*(2*pi*z.real*m).cos()
    err=4*q**(n+1)*(n+1)/(1-q)**2
    v+=(-err).union(err)
    direct=(y*abs(z.modular_eta())**4).log()
    assert direct.overlaps(v)
    return -((2*pi).log()+v)/4
if __name__=='__main__':
    c=core(188)
    t=shape(C(R('.5'),R(3).sqrt()/2))
    s=shape(C(0,1))
    h=t+c-R(2).log()/4
    print('core',c.str(43),'triangular constant',h.str(43))
    print('square constant',(s-t+h).str(43),'gap',(s-t).str(43))
    print('oblique',(shape(C(R('.35')/R('1.1'),pi/R('1.1')**2))+c-R(2).log()/4).str(22))

    assert R('-.37672107612492226505')<h<R('-.37672107612492226504')
    assert R('.00529225125826419836')<s-t<R('.00529225125826419837')
    y0=R(3).sqrt()/2
    q=R(1)/200
    assert (-2*pi*y0).exp()<q and (1+4*q+q*q)/(1-q)**4<R('1.05')
    assert 16*pi*pi*R('1.05')*y0**2*q<1
    assert core(80).overlaps(c) and core(80).rad()>c.rad()
    print('finite-part enclosures and Fourier dominance passed')
