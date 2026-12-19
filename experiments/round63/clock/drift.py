from score import *
def spans(x):
 n=101
 a=sum(x[:n])
 b=sum(i*z for i,z in enumerate(x[:n]))
 norm=.2*n*(n*n-1)/12
 yield (b-50*a)/norm
 for i in range(n,len(x)):
  a-=x[i-n]
  b+=100*x[i]-a
  a+=x[i]
  yield (b-50*a)/norm
def unwrap(z):return phase(list(map(cmath.phase,z)))
def drift(x,y):
 d=[a-b for a,b in zip(x,y)]
 return [max(map(abs,d)),max(abs(a-b) for a,b in zip(d,d[1:]))/.2]
def main():
 verify('drift')
 rows=[]
 for p in json.loads(Path('predictions.json').read_text()):
  if not Path("late%d_%d_%d.txt"%(p['s'],p['d'],p['age'])).exists():continue
  ctr,pilot,data=raw(p)
  ref=unwrap([complex(*z) for z in p['curves']['projected']])
  obs=unwrap(signal(pilot[-601:],6))
  for (R,k),x in sorted(data.items()):
   a,b=[unwrap(signal(x,j)) for j in [4,6]]
   local=[]
   for v,w in zip([a,b],p['rates'][str(R)]['projected']):
    y=list(spans(v))
    assert len(y)==501
    assert abs(y[-1]-slope(v[-101:]))<1e-9
    local.append(max(abs(u/w-1) for u in y))
   rows.append(dict(s=p['s'],d=p['d'],age=p['age'],R=R,k=k,local=local,projected=drift(b,ref),pilot=drift(b,obs)))
 name='drift.json' if len(rows)==180 else 'partial_drift.json'
 Path(name).write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
 for R in [6,8]:
  for key in ('local','projected','pilot'):
   for j in [0,1]:
    v=[r[key][j] for r in rows if r['R']==R]
    print(R,key,j,len(v),min(v),statistics.median(v),max(v))
if __name__=='__main__':main()
