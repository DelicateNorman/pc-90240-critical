"""Finite flux samples against the predicted constants. Not an asymptotic enclosure."""
from fibres import tri,square,skew,cost
import numpy as np
if not __debug__:raise ValueError('enable assertions')
values=[]
for basis,constant in [(tri,-.376721076124922265),(square,-.371428824866658067),(skew,-.19390348983563869)]:
    last=1.
    support=[]
    for n in [32,64,128,256,512]:
        check=cost(n,basis,ph=(np.pi*.41,-np.pi*.68))
        residual=check[1]-constant
        assert 0<residual<last and abs(check[2])<check[3]
        # A single phase is not the tracial integral; record sensitivity.
        phase=abs(check[1]-cost(n,basis,ph=(0,0))[1])
        last=residual
        support.append(check[0])
        print('sample',n,'residual %.9f normalized %.7f phase effect %.3g'%(residual,n*residual/np.log(n),phase))
    values.append(np.array(support))
a,b,c=values
print('square minus triangle',b-a)
print('oblique minus triangle',c-a)
assert np.all(a<b) and np.all(b<c)
assert abs((b-a)[-1]-.005292251258264198)<6e-6
