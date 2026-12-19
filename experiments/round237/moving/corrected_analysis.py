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
def main():
 c=design['cases'];raw={i:read(i) for i in range(len(c))}
 index={(x['family'],x['j'],x['L'],x['D'],x['sub']):i for i,x in enumerate(c)}
 rows=[];err=[];amps=[]
 for i,x in enumerate(c):
  E=x['A']**2*x['mass']*.5*(x['w']**2/design['params']['alpha']+x['m1']+design['params']['W']*x['gradient'])
  err.append(abs(E/x['energy']-1));amps.append(x['A']/x['Ainf'])
  f,j,L=x['family'],x['j'],x['L']
  if (x['D'],x['sub'])!=((4,8) if L==8 else (2,8)):continue
  for d,a in raw[i].items():
   v=x['goals'][d];target=v['value'];ratio=a['blend']/a['full']
   direction='counter' if x['source']*x['probe']<0 else 'parallel' if x['source']*x['probe']>0 else 'rest'
   row=dict(i=i,family=f,j=j,L=L,d=int(d),direction=direction,pred=v,D=ratio,ratio_error=ratio-v['scalar'])
   for k in ('full','blend'):
    z=dict(signal=a[k],normalized=a[k]/target,flip=a[k]*target<0,
         errors={y:a[k]/target-v[y] for y in ('lapse','scalar','rank','tensor')})
    if L==8:
     med=raw[index[f,j,L,2,8]][d][k]
     z['mesh']=(a[k]-med)/target;z['time']=(raw[index[f,j,L,2,16]][d][k]-med)/target
    row[k]=z
   rows.append(row)
 finest=[x for x in rows if x['L']==8]
 checks=dict(energy=max(err),amplitude=[min(amps),max(amps)],quadrature=design['quadrature'])
 for key in ('time','mesh'):
  values=[abs(x[k][key]) for x in finest for k in ('full','blend')]
  checks[key]=dict(worst=max(values),count=len(values),fails=sum(q>=.005 for q in values))
 summary={}
 for f in (0,1):
  for L in (1,2,4,8):
   for name in ('all','parallel','counter','rest'):
    w=[x for x in rows if x['family']==f and x['L']==L and (name=='all' or x['direction']==name)]
    if not w:continue
    y=dict(count=len(w),ratio_rms=rms(x['ratio_error'] for x in w),ratio_max=max(abs(x['ratio_error']) for x in w))
    for k,target in [('full','lapse'),('blend','scalar')]:
     y[k]={t:rms(x[k]['errors'][t] for x in w) for t in ('lapse','scalar','rank','tensor')}
     y[k]['worst']=max(abs(x[k]['errors'][target]) for x in w)
     y[k]['flips']=sum(x[k]['flip'] for x in w)
    summary[f'{f}_{L}_{name}']=y
 print(checks)
 for k,v in summary.items():
  if k.endswith('_all'):print(k,v)
 Path('corrected_results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,raw=raw),indent=2)+'\n')
if __name__=='__main__':main()
