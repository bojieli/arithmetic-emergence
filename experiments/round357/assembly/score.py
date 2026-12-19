from trace import *
import sys
coh=json.load(open('coherent_rank.json'))
prior=json.load(open('coherent.json'))
assert max(abs(v['late']['coherent'][1]-prior[n]['late']['u50'][1])for n,v in coh.items())<1e-12
D={}
for f in sorted(Path('.').glob('*.raw.gz')):
 n=f.name[:-7]
 if n.startswith(('mix','direct')):continue
 rows=read(f)
 assert len(rows)==1201
 D[n]=summarize(rows)
def stat(v):return [min(v),sum(v)/len(v),max(v)]
def add(name,obj):
 print(name,' '.join('%.6f'%v for v in obj))
print('count',len(D))
for k in ['dM','dE','edge','overlap']:print(k,max((x[k],n)for n,x in D.items()))
def mu(n):return D[n]['late']['incoherent'][1]if n in D else coh[n]['late']['coherent'][1]
def check(n,o,a,b):
 if n not in D or o not in D:return
 x=D[n];y=D[o];E=x['early'];L=x['late'];O=y['early']
 assert abs(x['E0']-y['E0'])<1e-12
 gain=mu(n)-mu(a)-mu(b)
 valid=(E['A'][0]>.15 and E['B'][2]<.01 and O['A'][2]<.05,L['A'][0]>.1 and L['B'][0]>.03,gain>.03,mu(n)-mu(o)>.03)
 add(n,[E['A'][0],E['B'][2],O['A'][2],L['A'][0],L['B'][0],L['A'][1],L['B'][1],*L['incoherent'],mu(o),gain,mu(n)-mu(o),*L['fraction']])
 print('criteria early/tags/gain/history',*valid)
 assert not all(valid)
print('case early Amin Bmax dispersedAmax late Amin Bmin Amean Bmean total(min mean max) dispersedmean gain advantage smaller_fraction(min mean max)')
for grid in ('std','refined','larger'):
 for p,k in [('','1'),('','2'),('heavy','1')]:
  g=p+grid;check(g+k+'p0',g+'-1p0',g+k+'a',g+'b')
check('in','out','ain','b')
check('v1_0p','v-1_0p','omit1','b')
print('coherent four-phase means vs deleting cross in readout only vs incoherent model total, max coherent smaller fraction')
for j in ['std1','std2','heavystd1','std-1','heavystd-1']:
 c=[coh[j+'p'+p]['late']for p in ('0','.5','1','1.5')]
 add(j,[v['coherent'][1]for v in c]+[v['incoherent'][1]for v in c]+[mu(j+'p0')]+[v['fraction'][2]for v in c])
print('grid sensitivity max absolute trace and mean difference in final interval')
for p,k in [('','1'),('','2'),('heavy','1'),('','-1'),('heavy','-1')]:
 for g in ['refined','larger']:
  a=p+'std'+k+'p0';b=p+g+k+'p0'
  if b not in D:continue
  mismatch=max(abs(x[8]+x[9]-y[8]-y[9])for x,y in zip(read(a+'.raw.gz'),read(b+'.raw.gz'))if x[0]>=20000)
  add(b,[mismatch,abs(mu(a)-mu(b))])
for k in ('std1','heavystd1'):
 if k+'rot'in D:
  mismatch=max(abs(x[t]-y[t])for x,y in zip(read(k+'p0.raw.gz'),read(k+'rot.raw.gz'))for t in (8,9,12,13,16,17))
  assert mismatch<1e-8
  print('phase invariance error',k,mismatch)
for k in D:
 if k.endswith(('a','b')):
  err=max(abs(x-y)for x,y in zip(D[k]['late']['incoherent'],coh[k]['late']['coherent']))
  print('omission',k,mu(k),'difference',err)
  assert err<1e-9
for v in D.values():assert v['dM']<1e-8 and v['dE']<2e-5 and v['overlap']<1e-8
if '--partial'not in sys.argv:assert len(D)==28
Path('summary.json').write_text(json.dumps(D,indent=1))
