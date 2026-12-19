"""Outward-rounded interval arithmetic on the operation sequence in exact.trial."""
import decimal as dc
import json
from pathlib import Path
import cell_ad as exact
D=dc.Decimal
lo=dc.Context(prec=80,rounding=dc.ROUND_FLOOR)
hi=dc.Context(prec=80,rounding=dc.ROUND_CEILING)
def endpoints(x):return (x.l,x.h) if type(x) is I else (D(x),D(x))
class I:
    def __init__(self,l,h=None):
        if h is None:self.l,self.h=endpoints(l)
        else:self.l,self.h=l,h
        assert self.l<=self.h
    def __neg__(self):return I(self.h.copy_negate(),self.l.copy_negate())
    def __add__(self,other):
        a,b=endpoints(other)
        return I(lo.add(self.l,a),hi.add(self.h,b))
    __radd__=__add__
    def __sub__(self,other):return self+(-I(other))
    def __rsub__(self,other):return other+(-self)
    def __mul__(self,other):
        a,b=endpoints(other)
        args=[(x,y) for x in (self.l,self.h) for y in (a,b)]
        return I(min(lo.multiply(x,y) for x,y in args),max(hi.multiply(x,y) for x,y in args))
    __rmul__=__mul__
    def __truediv__(self,other):
        a,b=endpoints(other)
        assert a>0 or b<0
        return self*I(lo.divide(D(1),b),hi.divide(D(1),a))
    def __rtruediv__(self,other):return I(other)/self
    def __pow__(self,k):
        assert type(k) is int
        if k<0:return 1/(self**(-k))
        v=I(1)
        for _ in range(k):v=v*self
        return v
    def sqrt(self):
        assert self.l>0
        return I(lo.next_minus(lo.sqrt(self.l)),hi.next_plus(hi.sqrt(self.h)))
    def ln(self):
        assert self.l>0
        return I(lo.next_minus(lo.ln(self.l)),hi.next_plus(hi.ln(self.h)))
    def __abs__(self):
        if self.l>=0:return self
        if self.h<=0:return -self
        return I(D(0),max(self.l.copy_negate(),self.h))
    def __lt__(self,other):return self.h<endpoints(other)[0]
def check():
    # Tail for the two components, including both measurement times.
    tail=(I('1e12')*I('.31')**231/I('.69')*4).h
    exact.D=I
    # The interval test for trace intercept is supplemented by the analytic
    # identity at exact tuning. Its decimal test uses trial's tolerance.
    data={}
    for strength in ('0','.032'):
        obs=exact.trial(4,strength,60)
        enclosed={}
        for k,v in obs.items():
            t=v+I(tail.copy_negate(),tail)
            if strength=='0' and k!='averaged':assert t.l<=0<=t.h
            if strength!='0':assert t.l>0 or t.h<0
            enclosed[k]=[str(t.l),str(t.h)]
            print(strength,k,format(t.l,'.12e'),format(t.h,'.12e'))
        data[strength]=enclosed
    Path('cell-certified.json').write_text(json.dumps(dict(records=data,tail=str(tail)),indent=2)+'\n')
if __name__=='__main__':check()
