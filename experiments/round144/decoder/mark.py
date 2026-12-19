from score import *
import sys,struct
def marks(directory):
    rows=[]
    for t in (40,50):
        for a in range(5):
            v=[complex(*p)for p in struct.iter_unpack('dd',Path(directory,f'{a+1}-{t}.bin').read_bytes())]
            C=[sum(w*z.conjugate()for w,z in zip(v[5*x+1::25],v[5*x::25])) for x in range(5)]
            E=[math.fsum(abs(z)**2 for z in v[j::25])for j in range(25)]
            for shift in range(5):
                for gauge in [False,True]:
                    profile=[0.]*25;err=0;tags=[]
                    for observed in range(5):
                        x=(observed-shift)%5
                        # Common phase cancels. A magnetic translation also twists the counter across y.
                        alpha=cmath.phase(C[x]*cmath.exp(-2j*delta*(shift if gauge else 0)))
                        tag=(2*round(alpha/delta))%5
                        tags.append(tag)
                        err=max(err,abs(math.remainder(alpha,delta)))
                        profile[5*tag:5*tag+5]=E[5*x:5*x+5]
                    assert len(set(tags))==5
                    result=transverse(profile,10*t-341)
                    rows.append(dict(time=t,a=a,shift=shift,gauge=gauge,error=err,decoded=result['product']))
    for g in (False,True):
        r=[x for x in rows if x['gauge']==g]
        print('magnetic shift',g,len(r),'correct',sum(x['decoded']==x['a']for x in r),'max phase deviation',max(x['error']for x in r))
        assert all(x['decoded']==(x['a']+(x['shift'] if g else 0))%5 for x in r)
    Path('marks.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':marks(sys.argv[1])
