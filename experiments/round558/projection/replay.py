from dual import *
import json
sys.path.append('../compact')
import redact
redact.root=Path('../compact/data')
y=np.array([redact.score(v) for v in redact.get('')])[:,redact.r==88].ravel()
z=json.load(open('../compact/sealed.json'))
L,R=[complex(*z[k]) for k in ('left','right')]
print('truth',L,R,y.mean())
c0=Dual(empirical)
for line in open('prediction.txt'):
    f=line.split()
    if len(f)==1: label=f[0];continue
    l,r=[complex(f[k]) for k in (2,4)]
    corrected=y.mean()-float(f[6])
    print(label,f[0],'error',abs(l-L),abs(r-R),float(f[8])-y.mean(),'corrected',corrected,'delta',corrected-c0.c.mean())
for reader in (empirical,projected):
    c=Dual(reader)
    print(reader.__name__,'Q D',c.q,c.D,'gains u v',*[1/np.sqrt(5*np.vdot(z,z).real) for z in (harmonic(c.template),c.odd)])
    u=(L+R)/2;v=(R-L)/2
    print('model exact amplitude mean error',c.c.mean()+c.bias(u)+c.D*abs(v)**2-y.mean())
    if reader==projected:
        for k in ['single','mix','i1']:
            print(k)
            d,t=dipole(projected,k);s=projected(k)[0]
            c.estimate(s,d,t)
            print('truth',t.mean())
