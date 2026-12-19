from score import *
def load(kind,d):
 db={}
 for line in Path(f'{kind}{d}.dat').read_text().splitlines():
  m,r,l,j,*a=line.split();w,*x=map(float,a)
  row=[complex(i,h) for i,h in zip(x[::2],x[1::2])]
  db.setdefault((keys[int(m)],int(r),int(j)),[]).append((w,row))
 return db
def extract(kind,w,z):
 out=age(w,z)
 if kind=='remainder':
  for g,b in zip(gammas,z[4:]):
   p=g*g
   x=p*(z[0]+p*b)
   assert abs(x)<.1
   residual=p*p*b+sum(((-1)**(i+1)/i)*x**i for i in range(2,25))
   out[str(g)]=-residual.imag/w
 return out
def compute(kind,d):
 db=load(kind,d)
 result={}
 for k in keys:
  out={}
  for leg,j in [('one',1),('two',2)]:
   stats={}
   for r in (1,2):
    rows=[]
    for t in (0,j):
     values=db[k,r,t]
     a=avg([extract(kind,w,z) for w,z in values])
     mean=[sum(x)/len(values) for x in zip(*(z for w,z in values))]
     b=extract(kind,values[0][0],mean)
     rows.append((a,b))
    stats[r]=[subtract(v,u,1./j) for u,v in zip(*rows)]
   sample={}
   for i,method in enumerate(('phase','amplitude')):
    x=subtract(stats[1][i],stats[2][i])
    table={}
    for g in gammas:
     s=x[str(g)];pred=g**4*x['second']
     prior=x.get(str(g/2))
     table[g]=dict(value=s,predicted=pred,relative=abs(s/pred-1) if pred else None,order=log2(abs(s/prior)) if s and prior else None)
    sample[method]=dict(terms=x,tests=table)
   out[leg]=sample
  result[k]=out
 return result
if __name__=='__main__':
 results={}
 for kind in ('direct','remainder'):
  results[kind]={}
  for d in (5,10,20):
   r=compute(kind,d);results[kind][d]=r
   for leg in ('one','two'):
    u=r['full'][leg]['phase']
    print(kind,d,leg,*[round(u['terms'][k]*1e9,6) for k in ('parallel','orthogonal','saturation','log','second')],u['tests'][.032])
 Path('higher.json').write_text(json.dumps(results,indent=1))
