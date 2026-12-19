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
   channels.setdefault(key,[]).append(scale*c['reception'][a][l]*math.fsum(t[k]*(p['W'] if k>=6 and jj<len(z)//2-1 else 1.) for jj,t in enumerate(z[j::2])))
  out[d]=dict(channels=channels,full=sum(map(sum,channels.values())),blend=sum(channels['II']))
 return out
def stats(v):
 a=list(map(abs,v));return dict(n=len(a),rms=rms(a),maximum=max(a),minimum=min(a)) if a else dict(n=0)
def main():
 c=design['cases'];raw={i:read(i) for i in range(len(c)) if Path(f'coefficient{i}.bin').exists()}
 rows=[];err=[];amps=[]
 for i,data in raw.items():
  x=c[i];f=x['family'];j=x['j'];L=x['L'];t=x['sub'];D=x['D']
  E=x['A']**2*x['mass']*.5*(x['w']**2/design['params']['alpha']+x['m1']+design['params']['W']*x['gradient'])
  err.append(abs(E/x['energy']-1));amps.append(x['A']/x['Ainf'])
  for d,a in data.items():
   v=x['goals'][d];target=v['value'];ratio=a['blend']/a['full']
   direction='counter' if x['probe']<0 else 'parallel'
   rows.append(dict(i=i,family=f,j=j,L=L,t=t,D=D,d=int(d),direction=direction,v=x['source'],u=x['probe'],goal=v,reference=abs(target/x['static'][d]),ratio=ratio,relative=ratio/v['scalar']-1,full=a['full']/target,blend=a['blend']/target))
 assert rows
 index={(r['family'],r['j'],r['L'],r['t'],r['D'],r['d']):r for r in rows}
 def get(x,L,t,D,j=None):
  return index.get((x['family'],x['j'] if j==None else j,L,t,D,x['d']))
 checks=dict(complete=len(raw),missing=[i for i in range(len(c)) if i not in raw],energy=max(err),amplitude=[min(amps),max(amps)],quadrature=design['quadrature'],flips={k:sum(r[k]<0 for r in rows) for k in ('full','blend')},weak=sum(r['reference']<.05 for r in rows))
 primary=[r for r in rows if (r['L'],r['t'],r['D'])==(16,32,2)]
 times=[];contrasts=[]
 for x in primary:
  y=get(x,16,16,2);z=get(x,16,64,2);a=get(x,16,16,4);b=get(x,16,32,2,x['j']+2)
  if x['direction']=='counter' and b:
   goal=x['goal'];contrasts.append(dict(family=x['family'],j=x['j'],d=x['d'],full=x['full']/b['full'],blend=x['blend']/b['blend'],R=goal['rank']/goal['scalar'],T=goal['tensor']/goal['scalar']))
  if not y:continue
  for k,ref in [('full',1.),('blend',x['goal']['scalar'])]:
   row=dict(k=k,i=x['i'],d=x['d'],ref=ref,first=x[k]-y[k])
   if z:
    last=z[k]-x[k]
    row.update(last=last,extrapolated=z[k]+last/3,richardson_error=(z[k]+last/3)/ref-1,order=math.log2(abs(row['first']/last)) if min(abs(row['first']),abs(last))>.0001*ref else None)
   if a:row['mesh']=a[k]-y[k]
   times.append(row)
 for key in ('first','last','mesh'):
  vals=[r for r in times if key in r]
  checks[key]=stats(r[key] for r in vals);checks[key]['fails']=sum(abs(r[key])>=.005 for r in vals)
  vals=[r[key]/r['ref'] for r in vals if r['k']=='blend']
  checks[key+'_scalar']=stats(vals);checks[key+'_scalar']['fails']=sum(abs(z)>=.02 for z in vals)
 a=[v['order'] for v in times if v.get('order')!=None];checks['order']=stats(z-2 for z in a);checks['order']['fails']=sum(not 1.8<=z<=2.2 for z in a)
 for k in ('full','blend'):
  checks[k+'_richardson']=stats(z['richardson_error'] for z in times if z['k']==k and 'last' in z)
  checks[k+'_contrast']=stats(z[k]-1 for z in contrasts)
 summary={}
 for f in (0,1):
  for way in ('counter','parallel'):
   for v in (1.,1.0625):
    w=[z for z in contrasts if z['family']==f and c[z['j']*2+f]['source']==v]
    if w:checks['contrast_'+str(f)+'_'+str(v)]={k:stats(z[k]-1 for z in w) for k in ('full','blend')}
   for L in (8,16,32):
    w=[r for r in rows if r['family']==f and r['direction']==way and (r['L'],r['t'],r['D'])==(L,32,2)]
    if not w:continue
    y=dict(relative=stats(x['relative'] for x in w),full_error=stats(x['full']-1 for x in w),blend_error=stats(x['blend']/x['goal']['scalar']-1 for x in w))
    for k in ('full','blend'):y[k]={t:stats(x[k]-x['goal'][t] for x in w) for t in ('lapse','scalar','rank','tensor')}
    summary[f'{f}_{way}_{L}']=y
 print(checks)
 for key,z in summary.items():print(key,z['full_error'],z['blend_error'],z['relative'])
 Path('corrected_results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,raw=raw,times=times,contrasts=contrasts),indent=2)+'\n')
if __name__=='__main__':main()
