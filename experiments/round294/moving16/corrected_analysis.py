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
 ref=json.loads(Path('reference.json').read_text());previous=json.loads(Path('corrected_input.json').read_text())
 pre={(z['family'],z['j'],z['sub']):i for i,z in enumerate(ref['cases']) if z['L']==8 and z['D']==2}
 raw={i:read(i) for i in range(len(design['cases'])) if Path(f'coefficient{i}.bin').exists()}
 index={(x['family'],x['j'],x['sub']):i for i,x in enumerate(design['cases']) if i in raw}
 rows=[];times=[];err=[];summary={}
 for (f,j,t),i in index.items():
  x=design['cases'][i];p=design['params']
  E=x['A']**2*x['mass']*.5*(x['w']**2/p['alpha']+x['m1']+p['W']*x['gradient'])
  err.append(abs(E/x['energy']-1))
  for d,w in raw[i].items():
   goal=x['goals'][d];v=goal['value']
   for L in ([16,8] if t!=32 else [16]):
    z=w if L==16 else previous['raw'][str(pre[f,j,t])][d]
    a={k:z[k]/v for k in ('full','blend')}
    rows.append(dict(f=f,j=j,t=t,L=L,d=d,goal=goal,ratio=a['blend']/a['full'],ratio_error=a['blend']/a['full']-goal['scalar'],**a))
   if t==8 and (f,j,16) in index:
    for k,b in [('full','lapse'),('blend','scalar')]:
     def q(h):return raw[index[f,j,h]][d][k]/v
     z=dict(f=f,j=j,d=d,k=k,first=q(16)-q(8))
     if (f,j,32) in index:
      delta=q(32)-q(16)
      z.update(last=delta,extrapolated=q(32)+delta/3,extra_error=q(32)+delta/3-goal[b],order=math.log2(abs(z['first']/delta)) if min(abs(z['first']),abs(delta))>.0001 else None)
     times.append(z)
 def stats(v,t):
  a=list(map(abs,v));return dict(n=len(a),rms=rms(a),maximum=max(a),fails=sum(z>=t for z in a)) if a else dict(n=0)
 checks=dict(energy=max(err),first=stats((z['first'] for z in times),.005),last=stats((z['last'] for z in times if 'last' in z),.002),order=stats((z['order']-2 for z in times if z.get('order')!=None),.2),extrapolated=stats((z['extra_error'] for z in times if 'last' in z),.015))
 for f in (0,1):
  for L in (8,16):
   a=[z for z in rows if z['f']==f and z['t']==16 and z['L']==L]
   if not a:continue
   s=dict(ratio=stats((z['ratio_error'] for z in a),.01))
   for k in ('full','blend'):s[k]={name:stats((z[k]-z['goal'][name] for z in a),.015) for name in ('lapse','scalar','rank','tensor')}
   summary[f'{f}_{L}']=s
 print(checks)
 for k,s in summary.items():print(k,s['ratio'],s['full']['lapse'],s['blend']['scalar'])
 Path('corrected_results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,raw=raw,times=times),indent=2)+'\n')
if __name__=='__main__':main()
