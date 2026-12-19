"""Compare signed decoders and fixed two-observation estimate from R59/filter."""
from run import *
def decode(z):
 return 3*round(5*cmath.phase(z)/math.tau)%5 if abs(z)>1e-24 else None
def score(direction,m,blank,data):
 out=[]
 for t in range(180,301,15):
  row=dict(axis=direction,m=m,blank=blank,t=t,direct=0,filtered=0,changed=0,old=0,total=0,direct_reverse=0,filtered_reverse=0,
   zero_direct=0,zero_filtered=0,nonzero_direct=0,nonzero_filtered=0,nonzero_reverse=0,nonzero_filtered_reverse=0,
   filtered_volume=0,filtered_plane=0)
  prior=[(complex(*r['signal']),r['a']*r['b']%5) for r in data.values() if r['blank']==blank and r['tick']==t-15]
  for a in range(5):
   for b in range(5):
    r=data[blank,a,b,t];k=a*b%5
    x=complex(*r['signal'])
    y=complex(*data[blank,a,b,t-15]['signal']) if t>180 else 0j
    d=decode(x*x);f=decode(x*x+y*y)
    assert d==r['pred']
    row['direct']+=d==k;row['filtered']+=f==k
    row['direct_reverse']+=d==(-k)%5;row['filtered_reverse']+=f==(-k)%5
    if k:
     row['nonzero_direct']+=d==k;row['nonzero_filtered']+=f==k
     row['nonzero_reverse']+=d==(-k)%5;row['nonzero_filtered_reverse']+=f==(-k)%5
    else:
     row['zero_direct']+=d==k;row['zero_filtered']+=f==k
    if not blank:
     for field in ('plane','volume'):
      row['filtered_'+field]+=f==k and all(v for name,v in r[field]['gates'].items() if name!='decode')
    for z,h in prior:
     if h==k:continue
     q=decode(x*x+z*z)
     row['total']+=1;row['changed']+=q==k;row['old']+=q==h
  if blank:row['filtered_volume']=row['filtered_plane']=None
  assert row['total']==(0 if t==180 else 480)
  out.append(row)
 names=('direct','filtered','changed','old','total','nonzero_direct','nonzero_reverse','nonzero_filtered','nonzero_filtered_reverse')
 totals={k:sum(r[k] for r in out) for k in names}
 print(direction,m,blank,totals)
 return dict(axis=direction,m=m,blank=blank,totals=totals,records=out)
out=[]
for axis,m in [(0,150),(0,300),(1,300),(2,300)]:
 if not Path(f'{axis}-{m}.txt').exists():continue
 rows=load(axis,m)
 for blank in (0,1):
  out.append(score(axis,m,blank,rows))
if len(out)==8:Path('filter.json').write_text(json.dumps(out,indent=1)+'\n')
