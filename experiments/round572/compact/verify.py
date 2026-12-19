from invert import *
from redact import assemble,get,score,r
import json,hashlib
h=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
assert h('sealed.json')==Path('commitment.txt').read_text().strip()
for path in ['prereg.sha256','frozen.sha256','projection.sha256','projected.sha256']:
 for line in open(path):
    digest,name=line.split()
    assert digest==h(name)
q=np.load('blind.npz')
assert q.files==['raw']
assert np.array_equal(q['raw'],assemble())
raw=get('');Y=np.array([score(a) for a in raw]);y=Y[:,r==88].ravel()
zero=score(np.load('data/b_290_-1_blind_2_0.05_1100.npz'))
c=zero[r==88][0]
labels=json.load(open('sealed.json'))['cases']
L,R=(np.array([complex(*b[k]) for b in labels]) for k in ('left','right'))
print('D290 zero baseline',zero[np.isin(r,[80,88,96])])
print('true L,R,y at R80,88,96')
for j in range(5):print(j,L[j],R[j],*Y[j,np.isin(r,[80,88,96])])
tests={}
for row in csv.DictReader(open('forecast.csv')):
 tests.setdefault(row['mode'],[]).append([complex(row['L']),complex(row['R']),float(row['bias']),float(row['rate'])])
for line in open('../projection/prediction.txt'):
 name,k,mode,a,b,t,v=line.split()
 tests.setdefault(name+'_'+mode,[]).append([complex(a),complex(b),float(t),float(v)])
A,B,C=model(Path('../projection'))
print('compact timing C',C,'baseline discrepancy',C[0]-c)
oracle=C@feats((L+R)/2,(R-L)/2)[0]
tests['oracle']=np.array([L,R,oracle-C[0],oracle]).T
rms=lambda a:np.sqrt(np.mean(abs(a)**2))
with open('scores.csv','w') as f:
 out=csv.writer(f);out.writerow('method case L R true forecast errorL errorR errorY errorBias'.split())
 for name,vals in tests.items():
    A,B,M,P=np.array(vals).T;P=P.real;M=M.real
    eL=abs(A-L);eR=abs(B-R);eY=abs(P-y);eB=abs(M-y+c)
    print(name,*np.round([max(np.maximum(eL,eR)),rms(np.r_[eL,eR]),max(eY),rms(eY),max(eB),rms(eB)],8),sum((eL<.02)&(eR<.02)&(eY<.025)&(eB<.025)))
    for j in range(5):out.writerow([name,j,L[j],R[j],y[j],P[j],eL[j],eR[j],P[j]-y[j],M[j]-y[j]+c])
for N,l in [(32,1),(64,2)]:
 print('R88 control max',N,l,max(abs(np.array([score(a,N,l) for a in raw])[:,r==88].ravel()-y)))
print('known-label rate formula errors',oracle-y)
