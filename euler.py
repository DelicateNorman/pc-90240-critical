"""Second core calculation using a closed integral and monotone-derivative EM bound."""
from flint import arb as R,arb_series as P,ctx,fmpq
if not __debug__:raise ValueError('enable assertions')
def core_em(m,p):
    ctx.prec=336
    ctx.cap=2*p+3
    def f(t):
        return 1/(4*t)-1/((t+1).sqrt()+t.sqrt())**2
    a=R(m)
    S=sum(f(R(k)) for k in range(1,m))
    b=(a*(a+1)).sqrt()
    primitive=a.log()/4-a*a-a+(a+R('.5'))*b-(a+R('.5')+b).log()/4
    tail=R('.125')-R(2).log()/4-primitive+f(a)/2
    y=f(P([a,1]))
    for j in range(1,p+1):
        term=R(fmpq.bernoulli(2*j))*y[2*j-1]/(2*j)
        assert y[2*j-1]<0
        tail-=term
    err=abs(term)
    return R.const_euler()/4-S-tail+(-err).union(err)
if __name__=='__main__':
    v=core_em(60,27)
    print('core Euler-Maclaurin',v.str(46))
    assert R('-.00234483337325335109030679838338028207282')<v<R('-.00234483337325335109030679838338028207281')
    from constants import core
    assert core(188).overlaps(v)
    from halves import radius
    pi=R.pi()
    tri=v-R(2).log()/4+radius(2*pi/R(3).sqrt(),R('.5'))
    print('triangular via doubling and EM',tri.str(44))
