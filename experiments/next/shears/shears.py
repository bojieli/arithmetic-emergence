"""Reversible torus shear experiments. Python >=3.10, standard library."""
import random, math, json, itertools
from pathlib import Path
from math import tau, sin, sqrt, erf
if not __debug__: raise RuntimeError('assertions required')

# Script generation concatenates independent unary records, with no product.
def script(a,b,mode='cross'):
    A=('X' if a>=0 else 'x')*abs(a)
    B=('Y' if b>=0 else 'y')*abs(b)
    if mode=='isolated': B=B.replace('Y','Z').replace('y','z')
    if mode=='reverse': A,B=B,A
    if mode=='cancel': return A+A.swapcase()+B+B.swapcase()
    return B+A+B.swapcase()+A.swapcase()

def run(program,xyz,q,alpha=0,ph=0,ps=0,kick=None):
    # X and Y are triangular shears. Z adds z directly into x and commutes with X.
    x,y,z=xyz
    for gate in program:
        if gate in 'Xx':
            v=y
            if alpha:v+=alpha*sin(tau*y+ph)/tau
            x=(x+(v if gate=='X' else -v)+(kick() if kick else 0))%q
        elif gate in 'Yy':
            v=z
            if alpha:v+=alpha*sin(tau*z+ps)/tau
            y=(y+(v if gate=='Y' else -v)+(kick() if kick else 0))%q
        elif gate in 'Zz':x=(x+(z if gate=='Z' else -z))%q
        else:raise KeyError(gate)
    return x,y,z

def decode(samples):
    return round(math.fsum((v-u+.5)%1-.5 for u,v in zip(samples,samples[1:]+samples[:1])))

def exact():
    gen=random.Random(392)
    results={}
    for q in [17,67,257,521]:
        hist={}
        for mode in ['cross','reverse','cancel','isolated']:
            n=good=over=0
            for a,b in itertools.product(range(-16,17),repeat=2):
                x0,y0=gen.randrange(q),gen.randrange(q)
                program=script(a,b,mode)
                x,y,z=run(program,(x0,y0,1),q)
                assert y==y0 and z==1
                d=(x-x0+q//2)%q-q//2
                # Numerical oracle available only after dynamics.
                target={'cross':a*b,'reverse':-a*b,'cancel':0,'isolated':0}[mode]
                assert (target-d)%q==0
                n+=1;good+=d==target;over+=abs(target)>q//2
            assert good+over==n
            hist[mode]=dict(total=n,signed=good,modular=n,alias=over)
        results[q]=hist
    return results

def nonlinear():
    gen=random.Random(63118)
    records=[]
    for n,alpha,sigma in [(17,0,0),(17,.5,0),(65,.5,.02),(129,.5,.02),(257,.5,.02)]:
        total=wrong=safe=bad_safe=local_bad=0
        for a,b in itertools.product(range(-6,7),repeat=2):
            p=script(a,b)
            x,y=gen.random(),gen.random()
            ph,ps=tau*gen.random(),tau*gen.random()
            sample=[]
            for j in range(n):
                u,v,z=run(p,(x,y,j/n),1.,alpha,ph,ps)
                assert abs((v-y+.5)%1-.5)<1e-11
                sample.append((u+gen.uniform(-sigma,sigma))%1)
            decoded=decode(sample)
            u=run(p,(x,y,1/n),1.,alpha,ph,ps)[0]
            point=round(n*((u-x+.5)%1-.5))
            target=a*b
            total+=1;wrong+=decoded!=target;local_bad+=point!=target
            # This oracle margin can instead use a prior bound |a|,|b|<=6.
            if abs(target)*(1+alpha)**2/n+2*sigma<.5:
                safe+=1;bad_safe+=decoded!=target
        assert bad_safe==0
        records.append(dict(N=n,alpha=alpha,sigma=sigma,total=total,wrong=wrong,certified=safe,
                            certified_errors=bad_safe,clean_single_point_errors=local_bad))
    return records

def noise():
    # q-grid units, independent Gaussian errors on each updated coordinate.
    gen=random.Random(909881)
    trials=10000;q=521;sd=.03
    def kick():return gen.gauss(0.,sd)
    rows=[]
    for a,b in [(1,16),(2,8),(4,4),(8,2),(16,1)]:
        p=script(a,b)
        xs=[run(p,(0.,0.,1.),q,kick=kick)[0] for _ in range(trials)]
        err=[(x-a*b+q/2)%q-q/2 for x in xs]
        rate=sum(abs(v)<.5 for v in err)/trials
        theory=sd*sqrt(a*a*abs(b)+2*abs(a))
        pred=erf(.5/(sqrt(2)*theory))
        assert abs(rate-pred)<.025
        rows.append(dict(a=a,b=b,trials=trials,pulses=len(p),predicted_sd=theory,
                         measured_rms=sqrt(math.fsum(x*x for x in err)/trials),
                         predicted_hit=pred,measured_hit=rate))
    return rows

def main():
    ans=dict(exact=exact(),winding=nonlinear(),noise=noise())
    Path(__file__).with_name('results.json').write_text(json.dumps(ans,indent=2)+'\n')
    print([r['cross'] for r in ans['exact'].values()])
    print(ans['winding'])
    print(ans['noise'])
if __name__=='__main__':main()
