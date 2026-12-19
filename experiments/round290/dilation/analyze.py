from reduce import *
def read(n):return json.loads(Path(n+'.json').read_text())
def stats(a,tol):
 v=list(map(abs,a));return dict(n=len(v),rms=math.sqrt(statistics.mean(t*t for t in v)),maximum=max(v),fails=sum(t>=tol for t in v))
def main():
 fixed={(z['index'],z['d']):z for z in read('fixed')[-1]}
 pred={(z['sub'],z['index'],z['d'],z['law']):z for z in read('predictions')}
 prev=read('previous')['cases'];earlier=read('source')['cases']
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
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,shifts=shifts,ratios=ratios,orders=orders,raw=raw),indent=2)+'\n')
if __name__=='__main__':main()
