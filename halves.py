"""Independent shape check using critical Gram values and a torus doubling identity."""
from flint import arb as R,ctx
if not __debug__:raise ValueError('enable assertions')
ctx.prec=320
pi=R.pi()
def radius(a,b,d=18):
    # |gamma|^2 = a*(j+b*k)^2 + pi^2/a*k^2 .
    # determinant pi^2, least eigenvalue above one by the trace and determinant of G-I.
    tr=a*(1+b*b)+pi**2/a
    assert tr>2 and pi**2-tr+1>0
    s=[R(0) for i in range(4)]
    for j in range(-d,d+1):
        for k in range(-d,d+1):
            norm=a*(j+b*k)**2+pi**2/a*k*k
            w=(-norm/2).exp()*(-1)**(j*k)
            s[0]+=w
            s[1]+=w*(-1)**j
            s[2]+=w*(-1)**k
            s[3]-=w*(-1)**(j+k)*norm/2
    l=d+1
    eta=16*l**3*(-R(l*l)/2).exp()
    assert (R(l+1)/l)**3*(-R(2*l+1)/2).exp()<R('.5')
    f,g,h,c=[v+(-eta).union(eta) for v in s]
    assert min(f,g,h,c)>0
    avg=((f*g*h).log()-2*R(2).log())/3
    return (avg-c.log())/4

if __name__=='__main__':
    square=radius(pi,R(0))
    tri=radius(2*pi/R(3).sqrt(),R('.5'))
    skew=radius(R('1.21'),R('.35')/R('1.1'))
    assert R('.00529225125826419836')<square-tri<R('.00529225125826419837')
    for t in (square,tri,skew,square-tri):
        print('doubling',t.str(38))
