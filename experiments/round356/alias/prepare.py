from modes import *
import json,random
N=122880;q=504;P=16384
main=(38352,59447,10298,34872,13774)
static=(38349,59450,10301,34875,13771)
cases=[('driven',main,1,.32,1),('detuned',tuple(k+39 for k in main),1,.32,1),('static',main,0,.32,1),('static_tuned',static,0,.32,1),('gamma_zero',main,1,0.,1),('half',main,1,.32,.5),('reversed',main,1,-.32,1),('quarter',main,1,.32,.25)]
fseed=.0001
base=Rule(N,q,main,1)
def norm(r):return sum(r.coeff(k)+r.coeff(k+q) for k in r.low)
Eref=(5e-7)**2*norm(base)
def solve(r,k,s):
    # real-field mode at positive spatial label k, either temporal orientation s
    t,p,_=r.eig(s*k)
    return p
def generated(r,A,g,k,z,period):
    t,p,_=r.eig(q)
    a,_,U=r.eig(k+q);b,_,V=r.eig(k)
    F=r.kernel(k+q,-k)*g*A*A*z
    x,y=0j,0j
    for f,v,w in zip(m.f(r.on),U,V):
        x,y=(2+.04*(f-r.sym(q)[0]))*x-y+.04*F*v*w,x
    cp=(y-x*p.conjugate())/(p-p.conjugate())
    cm=x-cp
    return cp*geom(a+b-t,period)*cmath.exp(1j*t),cm*geom(a+b+t,period)*cmath.exp(-1j*t)
def target():
    y=sum(generated(base,5e-7,.32,k,1,P)[1] for k in main)
    return y/abs(y)
def pack(k,x,y):return [k,x.real,x.imag,y.real,y.imag]
def plans():
    direction=target()
    for index,(name,low,on,g,scale) in enumerate(cases):
        r=Rule(N,q,low,on)
        A=scale*math.sqrt(Eref/norm(r))
        B=scale*math.sqrt(Eref*fseed/r.coeff(q))
        for batch in range(8):
            rng=random.Random(73009+batch)
            phi=[rng.uniform(-math.pi,math.pi) for k in low]
            rows=[]
            for phase in range(4):
                data=[]
                for k,a in zip(low,phi):
                    d=rng.uniform(-math.pi,math.pi) if phase else 0.
                    x=A*cmath.exp(1j*a)
                    y=A*cmath.exp(1j*(a+d))
                    data.append(pack(k,x,solve(r,k,-1)*x))
                    data.append(pack(k+q,y,solve(r,k+q,1)*y))
                for sign in (1,-1,0):
                    z=sign*B*direction
                    rows.append(data+[pack(q,z,solve(r,q,-1)*z)])
            yield dict(case=index,name=name,batch=batch,low=low,on=on,gamma=g,scale=scale,A=A,B=B,rows=rows)
if __name__=='__main__':
    v=list(plans())
    json.dump(v,open('plan.json','w'))
    with open('inputs.txt','w') as file:
        for j,d in enumerate(v):
            fields=[P,j,n,N,d['gamma'],d['on'],q]
            for waves in d['rows']:
                for w in waves:fields.extend(w)
            print(*fields,file=file)
    print('reference',Eref,'target',target())
