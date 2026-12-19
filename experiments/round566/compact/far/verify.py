from invert import *
import hashlib,json
from redact import assemble,get,score,r
h=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
assert h('sealed.json')==Path('commitment.txt').read_text().strip()
for path in ['prereg.sha256','frozen.sha256','projection.sha256']:
 for line in open(path):
    digest,name=line.split()
    assert digest==h(name)
for name,ids in [('blind',range(5))]:
 q=np.load(name+'.npz');arr=assemble(ids)
 for k in q.files:
    err=np.max(abs(q[k]-arr[k]));assert err<1e-9
    print('replay',name,k,err)
labels=json.load(open('sealed.json'))['cases']
L,R=(np.array([complex(*b[k]) for b in labels]) for k in ('left','right'))
raw=get('');Y=np.array([score(a) for a in raw]);y=Y[:,r==88].ravel()
print('true L,R,y at R80,88,96')
for j in range(5):print(j,L[j],R[j],*Y[j,np.isin(r,[80,88,96])])
tests={}
for row in csv.DictReader(open('forecast.csv')):
 tests.setdefault(row['kind']+'_'+row['mode'],[]).append([complex(row['L']),complex(row['R']),float(row['rate'])])
for line in open('../../projection/far_prediction.txt'):
 model,k,mode,a,b,t,v,*_=line.split()
 tests.setdefault(model+'_geometry_'+mode,[]).append([complex(a),complex(b),float(v)])
rms=lambda a:np.sqrt(np.mean(abs(a)**2))
with open('scores.csv','w') as f:
 c=csv.writer(f);c.writerow('method case L R true forecast errorL errorR errorY'.split())
 for name,vals in tests.items():
    A,B,P=np.array(vals).T;P=P.real
    eL=abs(A-L);eR=abs(B-R);eY=abs(P-y)
    print(name,*np.round([max(np.maximum(eL,eR)),rms(np.r_[eL,eR]),max(eY),rms(eY)],8),sum((eL<.02)&(eR<.02)&(eY<.025)))
    for j in range(5):c.writerow([name,j,L[j],R[j],y[j],P[j],eL[j],eR[j],P[j]-y[j]])
for N,l in [(32,1),(64,2)]:
 print('R88 control max',N,l,max(abs(np.array([score(a,N,l) for a in raw])[:,r==88].ravel()-y)))
print('known-label rate formula errors',predict((L+R)/2,(R-L)/2)-y)
print('D300 baseline',intercept(),'D260 baseline',z)
print('D300 oracle amplitudes plus D300 baseline shift errors',predict((L+R)/2,(R-L)/2)-z+intercept()-y)
print('unconstrained exit fraction, preclipped mean residual errors')
for name,vals in tests.items():
 A,B,P=np.array(vals).T
 if 'geometry' in name and 'primary' not in name:continue
 clip=lambda a:a*np.clip(abs(a),.3,1.1)/abs(a)
 aa=clip(A);bb=clip(B)
 outside=((abs(A)<.3)|(abs(A)>1.1)|(abs(B)<.3)|(abs(B)>1.1))
 adj=intercept()-z+P.real
 clamped=intercept()-z+predict((aa+bb)/2,(bb-aa)/2)
 print('shift',name,'outside',outside.sum(),'adjusted RMS',rms(adj-y),'post hoc clipped amp max',max(np.maximum(abs(aa-L),abs(bb-R))),'clipped adjusted RMS',rms(clamped-y))
