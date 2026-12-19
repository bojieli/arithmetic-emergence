from score import *
beta=((1+1/r)/2)**2
def local(k,pos):
    c=cfg(8,k);s=c['width'];sx=c['sx'];L=c['period'];M=c['M']
    q=[tau*i/L for i in range(-M,M+1)]
    X=[exp(-.25*(a/sx)**2+30j*hypot(c['mx'],speed*a))for a in q]
    A=[exp(-.25*((a-k)/s)**2+1j*(30*hypot(c['mu'],speed*a)+a*c['slope']))for a in q]
    M1=0j;dM=0j;U=[0j]*len(q);D=[0j]*len(q)
    for x,b in zip(q,X):
        for y,z in zip(q,X):
            last=0j;lp=0j;du=0j;dp=0j;W=mass**2+c2*(x*x+y*y)
            for j,(a,w) in enumerate(zip(q,A)):
                f=b*z*w;l=W+c2*a*a
                p=-1j*(sqrt(l)/beta if pos else c['alpha'])*f
                u1=beta*p;p1=-l/beta*f
                M1+=.5j*(f.conjugate()*lp-p.conjugate()*last)
                dM+=.5j*(u1.conjugate()*lp+f.conjugate()*dp-p1.conjugate()*last-p.conjugate()*du)
                U[j]+=f;D[j]+=u1
                last=f;lp=p;du=u1;dp=p1
    out={}
    for path,x,v in [('charge',phase(M1)*L/tau,(dM/M1).imag*L/tau),('drift',c['origin'],c['drift'])]:
        y=[exp(1j*w*x) for w in q];sig=sum(b*z for b,z in zip(y,U))
        freq=-(sum(b*z for b,z in zip(y,D))/sig).imag
        wave=(sum(b*z*p for b,z,p in zip(y,U,q))/sig).real
        out[path]=dict(x=x,v=v,freq=freq,wave=wave,rate=freq-wave*v)
    return out
if __name__=='__main__':
    scores=json.loads(Path('results.json').read_text())
    rows=[]
    for pos in (False,True):
        ref=local(0.,pos)
        for k in (.10,.125,.15,.20):
            res=local(k,pos)
            for path,y in res.items():
                y['age_rate']=y['rate']/ref[path]['rate']
                y['ratio']=(1-y['age_rate'])/(1-sqrt(1-y['v']**2/c2))
                if k==.125:
                    y['numerical']={d:scores[name(d,k,pos)]['results'][path]['first']['ratio']for d in (2,8,16,32,64,128)}
                print(pos,k,path,round(y['ratio'],6),y.get('numerical',''))
            rows.append(dict(k=k,pos=pos,ref=ref,record=res))
    Path('limits.json').write_text(json.dumps(rows,indent=1)+'\n')
