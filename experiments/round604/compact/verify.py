import json,csv,hashlib,zipfile
from pathlib import Path
from evaluate import t,d,r,w,field
from redact import assemble
import numpy as np
h=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()
assert h('sealed.json')==Path('commitment.txt').read_text().strip()
for path in ['prereg.sha256','frozen.sha256','projection.sha256','secondary.sha256']:
 for line in open(path):
    digest,name=line.split()
    assert digest==h(name)
with zipfile.ZipFile('blind.npz') as x:
 assert x.namelist()==['raw.npy']
 info=x.infolist()[0]
 assert info.date_time==(1980,1,1,0,0,0) and info.compress_type==0 and not info.extra and not info.comment and not x.comment
 assert len(x.read('raw.npy'))==361*2*2*5*8+128
assert np.array_equal(np.load('blind.npz',allow_pickle=False)['raw'],assemble(Path('data')))
print('metadata check, raw replay passed')
labels=json.load(open('sealed.json'))['cases']
D=np.array([b['distance'] for b in labels])
L,R=(np.array([complex(*b[k]) for b in labels]) for k in ('left','right'))
ref=np.load('../../round540/compact/data/a_0_0_rest_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def controls(k):
 return np.load(f'data/flat{k}.npz'),np.load(f'data/zero{k}.npz')
def rate(a,u,N=64,l=1):
 g=field(a,0,N,l);g0=field(u,0,N,l)
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-u['phi'])/slope(ref['phi'])-w@(g-g0)-kin)
ctrl={k:controls(k) for k in range(5)}
cases=[np.load(f'data/case{i}.npz') for i in range(len(D))]
def actual(N=64,l=1):
 return np.array([rate(a,ctrl[k][0],N,l) for a,k in zip(cases,range(5))])
Y=actual();y=Y[:,r==88].ravel()
c=np.array([rate(ctrl[k][1],ctrl[k][0])[r==88][0] for k in range(5)])
print('cases D,L,R,rate(80,88,96),baseline')
for j in range(len(D)):print(j,D[j],L[j],R[j],*Y[j,np.isin(r,[80,88,96])],c[j])
print('timing control maxima R88',max(abs(actual(32)[:,r==88].ravel()-y)),max(abs(actual(64,2)[:,r==88].ravel()-y)))
T=np.array([p['start'] for p in labels]);G=np.array([p['gain'] for p in labels]);print('start and gain',T,G)
modes={}
for name in ['../local/prediction.txt','compact.txt']:
 for line in open(name):
    if line.startswith('ranks'):continue
    mode,i,k,a,b,bias,v,start,gain,*aux=line.split()
    modes.setdefault(mode,[]).append([int(i),float(k),complex(a),complex(b),float(bias),float(v),int(start),float(gain)])
with open('scores.csv','w') as f:
 out=csv.writer(f);out.writerow('mode case trueD selectedD L R trueY forecastY trueBias forecastBias errorL errorR errorY errorBias errorD start estimated_start gain estimated_gain pass stricter'.split())
 for mode,values in modes.items():
    values.sort()
    assert [v[0] for v in values]==list(range(5))
    _,k,a,b,bias,v,st,gn=map(np.array,zip(*values))
    ea,eb,ey,ec=abs(a-L),abs(b-R),abs(v-y),abs(bias-y+c)
    passed=(abs(k-D)<1)&(ea<.02)&(eb<.02)&(ey<.025)&(ec<.025)
    passed&=(T==st)&(abs(gn-G)<.02)
    strict=passed&(abs(gn/G-1)<.01)
    print(mode,'time',sum(T==st),'D',sum(abs(k-D)<1),'joint',sum(passed),'strict',sum(strict),'max gain absolute,relative',max(abs(gn-G)),max(abs(gn/G-1)),'max err D,A,Y,B',max(abs(k-D)),max(np.maximum(ea,eb)),max(ey),max(ec),'signed D errors',k-D)
    for j in range(5):out.writerow([mode,j,D[j],k[j],L[j],R[j],y[j],v[j],y[j]-c[j],bias[j],ea[j],eb[j],v[j]-y[j],bias[j]-y[j]+c[j],k[j]-D[j],T[j],st[j],G[j],gn[j],int(passed[j]),int(strict[j])])
for mode,values in modes.items():
 if 'origin' in mode or mode=='center':
    _,k,a,b,bias,v,st,gn=map(np.array,zip(*sorted(values)))
    gap=np.maximum(abs(a-R),abs(b-L))
    mirror=np.minimum(gap,np.maximum(abs(a-L),abs(b-R)))
    print(mode,'unordered',mirror,'mirror lower bound',abs(L-R)/2,'timing error',v-y)
for key in ['analytic','calibrated']:
 q=np.array([float(row[key]) for row in csv.DictReader(open('center.csv'))])
 print(key,'center-only carrier D error',q-D)
