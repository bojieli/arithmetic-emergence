from launch import *
import math,statistics,struct
def rms(a):return math.sqrt(statistics.mean(x*x for x in a))
def read(i):
 c=design['cases'][i];p=design['params']
 z=list(struct.iter_unpack('<12d',Path(f'coefficient{i}.bin').read_bytes()))
 assert len(z)==2*(8*c['L']*c['sub']+1)
 scale=.032**2*p['rho']*p['W']*c['L']/c['Q']
 out={}
 for j,d in enumerate(c['goals']):
  channels={}
  for k in range(12):
   a=k//6;b=k%6//3;l=k%3
   key='IS'[b]+'IS'[a]
   channels.setdefault(key,[]).append(scale*c['reception'][a][l]*math.fsum(t[k] for t in z[j::2]))
  out[d]=dict(channels=channels,full=sum(map(sum,channels.values())),blend=sum(channels['II']))
 return out
def stats(v):
 a=list(map(abs,v));return dict(n=len(a),rms=rms(a),maximum=max(a),minimum=min(a)) if a else dict(n=0)
def main():
 c=design['cases'];raw={i:read(i) for i in range(len(c)) if Path(f'coefficient{i}.bin').exists()}
 ref=json.loads(Path('axial.json').read_text());rows=[];err=[]
 for i,record in raw.items():
  x=c[i];f=x['family'];j=x['j'];L=x['L'];t=x['sub'];D=x['D']
  E=x['A']**2*x['mass']*.5*(x['w']**2/design['params']['alpha']+x['m1']+design['params']['W']*x['gradient'])
  err.append(abs(E/x['energy']-1))
  for d,a in record.items():
   v=x['goals'][d];goal=v['value'];ratio=a['blend']/a['full']
   way='axial' if j==4 else 'opposed' if x['probe']<0 else 'forward'
   r=dict(i=i,family=f,j=j,L=L,t=t,D=D,d=int(d),direction=way,y=x['uy'],v=x['source'],u=x['probe'],goal=v,reference=abs(goal/x['static'][d]),ratio=ratio,relative=ratio/v['scalar']-1,full=a['full']/goal,blend=a['blend']/goal)
   rows.append(r)
 ix={(r['family'],r['j'],r['L'],r['t'],r['D'],r['d']):r for r in rows}
 changes=[];summary={}
 for x in rows:
  if (x['L'],x['t'],x['D'])!=(16,32,2):continue
  def compare(y,name):
   if y:changes.append(dict(i=x['i'],d=x['d'],name=name,full=x['full']-y['full'],blend=x['blend']-y['blend'],scalar=(x['blend']-y['blend'])/x['goal']['scalar']))
  if x['j']==4:
   compare(next(v for v in ref if v['family']==x['family'] and v['d']==x['d']),'axial');continue
  if x['y']<0:continue
  for j,t,D,name in [(x['j']+1,32,2,'parity'),(x['j'],16,2,'first'),(x['j'],64,2,'last'),(x['j'],32,4,'mesh')]:
   compare(ix.get((x['family'],j,16,t,D,x['d'])),name)
 checks=dict(completed=len(raw),missing=[i for i in range(len(c)) if i not in raw],energy=max(err),quadrature=design['quadrature'],integral=design['axial'],flips={k:sum(r[k]<0 for r in rows) for k in ('full','blend')})
 for name in ('axial','parity','first','last','mesh'):
  vals=[r for r in changes if r['name']==name];checks[name]={}
  for k in ('full','blend','scalar'):
   z=stats(q[k] for q in vals);tol=1e-7 if name in ('axial','parity') else (.02 if k=='scalar' else .005)
   z['fails']=sum(abs(q[k])>=tol for q in vals);checks[name][k]=z
 for f in (0,1):
  for way in ('opposed','forward'):
   for L in (8,16,32):
    w=[r for r in rows if r['family']==f and r['direction']==way and (r['L'],r['t'],r['D'])==(L,32,2)]
    if not w:continue
    y=dict(relative=stats(x['relative'] for x in w),full_error=stats(x['full']-1 for x in w),blend_error=stats(x['blend']/x['goal']['scalar']-1 for x in w))
    for k in ('full','blend'):y[k]={z:stats(x[k]-x['goal'][z] for x in w) for z in ('lapse','scalar','rank','tensor')}
    summary[f'{f}_{way}_{L}']=y
 print(checks)
 for k,y in summary.items():print(k,y['full_error'],y['blend_error'],y['relative'])
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,raw=raw,changes=changes),indent=2)+'\n')
if __name__=='__main__':main()
