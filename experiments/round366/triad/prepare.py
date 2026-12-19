from modes import *
import random,json
P=16384
# signed orientation e indicates temporal angle of the positive spatial coefficients k and q.
triples=[(122880,1252,33370,-1),(122880,2530,6938,-1),(122880,3751,39907,-1),
         (61440,621,4406,-1),(122880,504,38352,-1),
         (122880,16,256,1),(122880,1252,6,1),(122880,2530,2,1)]
def matched(N,q,k,e):
    if e>0:return k
    r=Rule(N,q,(k,),0)
    return min(range(k-100,k+101),key=lambda i:abs(r.theta(i)+r.theta(i+q)+r.theta(q)-math.tau))
def measure(N,q,k,e,on):
    r=Rule(N,q,(k,),on)
    a,_,A=r.eig(-e*k);b,_,B=r.eig(k+q);c,_,C=r.eig(-e*q)
    d=a+b+c
    F=sum(x*y*z for x,y,z in zip(A,B,C))
    h=F*geom(d,P)
    return r,dict(angles=[a,b,c],mismatch=(d-(math.tau if e<0 else 0))*P,
                  factor=[h.real,h.imag],profile=[F.real,F.imag],K=r.kernel(-k,k+q))
def prediction(d,row):
    r,z=measure(d['N'],d['q'],d['k'],d['e'],d['on'])
    x,y,v=[complex(*w[1:3]) for w in row]
    flux=.5*n*n*d['g']*z['K']*(x.conjugate()*y*v.conjugate()*complex(*z['factor'])).imag/d['Q']
    return dict(flux=flux,work=[w*flux for w in z['angles']])
def cases():
    rng=random.Random(902881)
    for idx,(N,q,k,e) in enumerate(triples):
        ref,d=measure(N,q,k,e,1)
        kstat=matched(N,q,k,e)
        phase=complex(*d['factor']);phase*=1j*e/abs(phase)
        # Im[(factor)*conj(phase)] has sign -e, so target q work is positive.
        u,v=rng.uniform(-math.pi,math.pi),rng.uniform(-math.pi,math.pi)
        for name,on,l,g,amp in [('driven',1,k,.32,1),('half',1,k,.32,.5),('static',0,kstat,.32,1),
                               ('null',1,k,0.,1),('opposite',1,k,-.32,1)]:
            r,w=measure(N,q,l,e,on)
            total=(1.5e-7*amp)**2*(ref.coeff(k)+ref.coeff(k+q))
            a=math.sqrt(total/(r.coeff(l)+r.coeff(l+q)))
            b=math.sqrt(total*.0001/r.coeff(q))
            rows=[]
            for m0 in range(6):
                for sig in (1,-1):
                    lower=a*cmath.exp(1j*u)
                    upper=a*cmath.exp(1j*v)
                    seed=sig*b*phase*cmath.exp(1j*(v-u+m0*math.pi/6))
                    wave=[]
                    for j,x,t in [(l,lower,e),(l+q,upper,1),(q,seed,e)]:
                        p=x*r.eig(t*j)[1]
                        wave.append([j,x.real,x.imag,p.real,p.imag])
                    rows.append(wave)
            yield dict(label=idx,N=N,q=q,k=l,e=e,on=on,g=g,name=name,amp=amp,Q=total,rows=rows,**w)
if __name__=='__main__':
    matrix=list(cases());forecasts=[]
    with open('inputs.txt','w') as out:
        for j,d in enumerate(matrix):
            fields=[P,j,n,d['N'],d['g'],d['on'],d['q']]
            for w in d['rows']:
                for x in w:fields.extend(x)
            print(*fields,file=out)
            z=[prediction(d,w) for w in d['rows'][::2]]
            forecasts.append(z)
            if d['name'] in ('driven','static'):print(d['label'],d['k'],d['name'],f"{d['mismatch']:.4g}",*[format(x,'.5g') for x in z[0]['work']])
    json.dump(matrix,open('plan.json','w'))
    json.dump(forecasts,open('forecast.json','w'),indent=1)
