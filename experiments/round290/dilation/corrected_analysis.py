from launch import *
import math,struct,statistics,functools
stations=(-30,-24,24,30)
p=design['params']
@functools.lru_cache(None)
def action(R):
 total=0.
 for x in range(15*R+1):
  for y in range(x+1):
   for w in range(y+1):
    r=math.sqrt(x*x+y*y+w*w)/(5*R)
    if r>=3:break
    taper=1 if r<=2.5 else .5+.5*math.cos(2*math.pi*(r-2.5))
    wt=2**sum(i!=0 for i in (x,y,w))*(1 if x==w else 3 if x==y or y==w else 6)
    total+=wt*math.exp(-r*r)*taper*taper
 return total*.01**2*p['detector']
def evaluate(i):
 x=design['cases'][i]
 z=list(struct.iter_unpack('<12d',Path(f'coefficient{i}.bin').read_bytes()))
 assert len(z)==4*(8*x['dilation']*x['sub']+1)
 out={}
 for j,d in enumerate(stations):
  modes={};scale=.032**2*p['rho']*p['W']/action(x['scale'])
  for k in range(12):
   a=k//6;b=k%6//3;l=k%3
   label='IS'[b]+'IS'[a]
   modes.setdefault(label,[]).append(scale*p['reception'][a][l]*math.fsum(t[k]*(p['W'] if k>=6 and jj<len(z)//4-1 else 1.) for jj,t in enumerate(z[j::4])))
  out[d]=dict(modes=modes,blend=sum(modes['II']),full=sum(map(sum,modes.values())),uni_blend=modes['II'][0],uni_full=sum(a[0] for a in modes.values()))
 return out

def read(n):return json.loads(Path(n+'.json').read_text())
def stats(a,tol):
 v=list(map(abs,a));return dict(n=len(v),rms=math.sqrt(statistics.mean(t*t for t in v)),maximum=max(v),fails=sum(t>=tol for t in v))
def main():
 fixed={(z['index'],z['d']):z for z in read('fixed')[-1]}
 pred={(z['sub'],z['index'],z['d'],z['law']):z for z in read('predictions')}
 prev=read('corrected_input')['cases'];earlier=read('source')['cases']
 raw={};jobs={}
 for j,z in enumerate(earlier):
  if z['dilation']>1 and z['scale']==2:jobs[z['dilation'],z['sub'],z['index']]=prev[str(j)]
 for i,z in enumerate(design['cases']):
  if not Path(f'coefficient{i}.bin').exists():continue
  raw[i]={str(k):v for k,v in evaluate(i).items()};jobs[z['dilation'],z['sub'],z['index']]=raw[i]
 rows=[];shifts=[];ratios=[];orders=[]
 for (L,t,j),a in sorted(jobs.items()):
  for d in stations:
   for law in ('full','blend'):
    f=pred[t,j,d,law];base=abs(fixed[0,d][law]);goal=fixed[j,d][law]
    def signal(r):return L*jobs[L,r,j][str(d)][law]
    y=signal(t)
    rows.append(dict(L=L,t=t,j=j,d=d,law=law,signal=y,discrete=f['complete'],continuous=goal,err=(y-f['complete'])/base,continuous_error=(y-goal)/base,flip=y*goal<0))
    if (L,2*t,j) in jobs:
     delta=(signal(2*t)-y)/base
     alt={k:(pred[2*t,j,d,law][k]-f[k])/base for k in ('complete','path')}
     shifts.append(dict(L=L,t=t,j=j,d=d,law=law,delta=delta,forecast=alt,error=delta-alt['complete'],path_error=delta-alt['path']))
     if (L,4*t,j) in jobs:
      other=(signal(4*t)-signal(2*t))/base
      if min(abs(delta),abs(other))>.0001:orders.append(dict(L=L,t=t,j=j,d=d,law=law,order=math.log2(abs(delta/other))))
   if j and (L,t,0) in jobs:
    u=a[str(d)];b=jobs[L,t,0][str(d)]
    D=(u['blend']/b['blend'])/(u['full']/b['full']);target=fixed[j,d]['D']
    ratios.append(dict(L=L,t=t,j=j,d=d,D=D,limit=target,error=D-target))
 checks={};summary={}
 for L in (2,4,8,16):
  for t in (8,16,32):
   z=[v for v in rows if v['L']==L and v['t']==t]
   w=[v for v in shifts if v['L']==L and v['t']==t]
   r=[v for v in ratios if v['L']==L and v['t']==t]
   key=f'{L}_{t}'
   if z:
    summary[key]=dict(discrete=stats([x['err'] for x in z],.01),continuous=stats([x['continuous_error'] for x in z],.01),flips=sum(x['flip'] for x in z))
    if r:summary[key]['ratio']=stats([x['error'] for x in r],.005)
   if w:checks[key]=dict(difference=stats([x['delta'] for x in w],.005),complete=stats([x['error'] for x in w],.001),path=stats([x['path_error'] for x in w],.001))
 if orders:checks['order']=stats([x['order']-2 for x in orders],.20)
 print(checks,summary)
 Path('corrected_results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,shifts=shifts,ratios=ratios,orders=orders,raw=raw),indent=2)+'\n')
if __name__=='__main__':main()
