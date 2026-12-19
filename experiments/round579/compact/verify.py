import json,csv,hashlib,zipfile
from pathlib import Path
from evaluate import t,d,r,w,field
from redact import assemble
import numpy as np
h=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()
assert h('sealed.json')==Path('commitment.txt').read_text().strip()
for path in ['prereg.sha256','frozen.sha256','projection.sha256','projected.sha256','diagnostic.sha256']:
 for line in open(path):
    digest,name=line.split()
    assert digest==h(name)
with zipfile.ZipFile('blind.npz') as x:
 assert x.namelist()==['raw.npy']
 info=x.infolist()[0]
 assert info.date_time==(1980,1,1,0,0,0) and info.compress_type==0 and not info.extra and not info.comment and not x.comment
 assert len(x.read('raw.npy'))==681*2*2*5*8+128
assert np.array_equal(np.load('blind.npz',allow_pickle=False)['raw'],assemble(Path('data')))
print('metadata check, raw replay passed')
labels=json.load(open('sealed.json'))['cases']
D=np.array([b['distance'] for b in labels])
L,R=(np.array([complex(*b[k]) for b in labels]) for k in ('left','right'))
ref=np.load('../../round540/compact/data/a_0_0_rest_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def controls(k):
 root=Path(f'../../round{dict(zip([260,280,290],[540,568,572]))[k]}/compact/data')
 uni=np.load(root/f'b_{k}_0_flat_2_0.05_1100.npz')
 zero=np.load(root/(f'b_{k}_0_cut_2_0.05_1100.npz' if k==260 else f'b_{k}_-1_blind_2_0.05_1100.npz'))
 return uni,zero
def rate(a,u,N=64,l=1):
 g=field(a,0,N,l);g0=field(u,0,N,l)
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-u['phi'])/slope(ref['phi'])-w@(g-g0)-kin)
ctrl={k:controls(k) for k in set(D)}
cases=[np.load(f'data/case{i}.npz') for i in range(len(D))]
def actual(N=64,l=1):
 return np.array([rate(a,ctrl[k][0],N,l) for a,k in zip(cases,D)])
Y=actual();y=Y[:,r==88].ravel()
c=np.array([rate(ctrl[k][1],ctrl[k][0])[r==88][0] for k in D])
print('cases D,L,R,rate(80,88,96),baseline')
for j in range(len(D)):print(j,D[j],L[j],R[j],*Y[j,np.isin(r,[80,88,96])],c[j])
print('timing control maxima R88',max(abs(actual(32)[:,r==88].ravel()-y)),max(abs(actual(64,2)[:,r==88].ravel()-y)))
modes={}
cand={(int(row['case']),int(row['D'])):row for row in csv.DictReader(open('candidates.csv'))}
for row in csv.DictReader(open('distance.csv')):
 i,k=int(row['case']),int(row['chosen'])
 if row['mode'] in ['affine_snapshot','affine_average']:continue # rank saturates observations, all candidate models tie
 for mode,key in [(row['mode'],k)]+([('without_true',int(row['runnerup']) if k==D[i] else k)] if row['mode']=='affine_direct' else []):
    a=cand[i,key]
    estimates=[float(row[t]) for t in ('best','second','third')]
    if mode=='without_true':estimates.pop([int(row[t]) for t in ('chosen','runnerup','last')].index(int(D[i])))
    modes.setdefault(mode,[]).append([i,key,complex(a['L']),complex(a['R']),float(a['bias']),float(a['y']),*estimates[:2]])
for line in open('../distance/prediction.txt'):
 mode,i,k,a,b,bias,v,first,second=line.split()
 modes.setdefault('geometry_'+mode,[]).append([int(i),int(k),complex(a),complex(b),float(bias),float(v),float(first),float(second)])
with open('scores.csv','w') as f:
 out=csv.writer(f);out.writerow('mode case trueD selectedD L R trueY forecastY trueBias forecastBias errorL errorR errorY errorBias gap ratio pass'.split())
 for mode,values in modes.items():
    values.sort()
    assert [v[0] for v in values]==list(range(5))
    _,k,a,b,bias,v,first,second=map(np.array,zip(*values))
    ea,eb,ey,ec=abs(a-L),abs(b-R),abs(v-y),abs(bias-y+c)
    gap=second-first;ratio=second/np.maximum(1e-18,first)
    passed=(k==D)&(ea<.02)&(eb<.02)&(ey<.025)&(ec<.025)
    print(mode,'correct',sum(k==D),'joint',sum(passed),'max err A,Y,B',max(np.maximum(ea,eb)),max(ey),max(ec),'min gap,ratio',min(gap),min(ratio))
    for j in range(5):out.writerow([mode,j,D[j],k[j],L[j],R[j],y[j],v[j],y[j]-c[j],bias[j],ea[j],eb[j],v[j]-y[j],bias[j]-y[j]+c[j],gap[j],ratio[j],int(passed[j])])
for mode in ('direct','slope'):
 h=np.array([int(row['distance']) for row in csv.DictReader(open('interpolate.csv')) if row['mode']==mode])
 print('interpolation',mode,h,'errors',h-D)
