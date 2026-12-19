from fit import *
with tempfile.TemporaryDirectory()as d:
 for name in ['predict','decode']:
  sp.run(['c++','-O3','-std=c++17',name+'.cpp','-o',d+'/'+name],check=True)
 data=templates(d+'/predict',shifts=[(k/100,k/100)for k in range(-16,17)])
 inp=''.join(' '.join(map(str,x))+'\n'for x,t in data)
 inp+=''.join(' '.join(str(v/.00032)for v in json.loads(row)[:265])+'\n'for row in gzip.open('inputs.gz'))
 result=sp.check_output([d+'/decode'],input=inp,text=True)
out=[];fits=[]
for l in result.splitlines():
 row=list(map(float,l.split()));assert len(row)==60
 tick,s1,s2,rss=row[:4];shift=[s1,s2];X=row[4:20]
 def signal(k):
  return sum(complex(*X[i:i+2])for i in range(k+2,k+8,2))
 mag=abs(signal(0)+signal(8))
 powers=[X[i]for i in (0,1,8,9)]
 levels=[abs(cmath.exp(1j*i*math.tau/5)+cmath.exp(.181j))for i in range(5)]
 label=5;corrected=-1
 if min(powers)>.2:
  A=math.sqrt(X[0]*X[1]);B=math.sqrt(X[8]*X[9])
  corrected=math.sqrt(max(0,2+(mag**2-A*A-B*B)/(A*B)))
  k=min(range(5),key=lambda k:abs(levels[k]-corrected))
  if abs(levels[k]-corrected)<.09:label=k
 fits.append([label,tick,shift,rss,powers,corrected,[x*.00032 for x in row[20:]]])
assert len(fits)==5875
for i in range(0,len(fits),5):
 batch=fits[i:i+5]
 assert [r[1]for r in batch]==list(range(5))
 out.append(min(batch,key=lambda x:x[3]))
Path('alternatives.json').write_text(json.dumps(fits))
Path('predictions.json').write_text(json.dumps(out))
