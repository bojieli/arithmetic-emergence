from forecast import *
from array import array
pred={int(k):v for k,v in json.loads(Path('prediction.json').read_text()).items()}
def trigger(v,h):
 if v[0]>=h:return [0,0.]
 for j in range(1,len(v)):
  if v[j]>=h:return [j,.2*(j-1+(h-v[j-1])/(v[j]-v[j-1]))]
 return [None,None]
def template(n,clock):
 u=pred[n]['trace']
 if clock=='raw':return [x*e[k%4] for k,x in enumerate(u)]
 if clock=='skew':return [.5*(u[k]+u[max(0,k-1)]) for k in range(len(u))]
 return u
def study(key):
 n,a,g,d=params(key)
 checks=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert checks==rows(key)
 recordings={}
 with open(key+'.bin','rb') as f:
  for _,m,s,_ in checks:
   v=array('d')
   v.fromfile(f,301*12)
   if sys.byteorder!='little':v.byteswap()
   recordings[int(m),int(s)]=v
  assert not f.read()
 def read(m,s,j,clock):
  v=recordings[m,s]
  normal=.0002*disk(n,radii[j])
  def sample(k):
   i=max(0,k-1) if clock=='skew' else k
   p=v[12*k+j]/(1. if clock=='raw' else e[k%4])
   r=v[12*i+j+6]/(1. if clock=='raw' else e[i%4])
   return (p if clock=='direct' else .5*(p-r))/normal
  return [sample(k) for k in range(301)]
 out={}
 for m,s in recordings:
  if s!=1:continue
  for j,r in enumerate(radii):
   for clock in ('sync','skew','raw','direct'):
    z=template(n,clock)
    h=.5*peak(z,40)[1]
    p=read(m,1,j,clock)
    q=read(m,-1,j,clock)
    no=read(m,0,j,clock)
    pair=[.5*(x-y) for x,y in zip(p,q)]
    def calc(t):
     try:return timing(t,z,40)
     except ValueError:return None
    item=dict(active=trigger(p,h),vacuum=trigger(z,h),absent=trigger(no,h),
        residual=max(map(abs,no))/h,signal=calc(p),paired=calc(pair),trace_error=max(abs(u-w) for u,w in zip(p,z)))
    out[f'{m}/{r}/{clock}']=item
    if clock=='sync' and r in (8,16):
     print(key,m,r,item['active'],item['residual'],item['signal'] and item['signal']['fit']*1e6,item['paired']['fit']*1e6)
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 return out
def summary(data):
 out={}
 for k in ('main','large'):
  n=params(k)[0]
  subset=data[k]
  row={}
  for r in (8,16):
   u=subset[f'1/{r}/sync']
   h=u['signal']['fit']
   ctl=subset[f'4/{r}/sync']['signal']
   item=dict(shift=h,ratio_pair=u['paired']['fit']/h,uniform={q:ctl[q]/pred[n]['uniform'][q] for q in ('fit','peak_shift')},
     vacuum_error=subset[f'0/{r}/sync']['trace_error'],tick_difference=u['active'][0]-u['vacuum'][0],
     clock_shifts={clk:subset[f'1/{r}/{clk}']['signal'] and subset[f'1/{r}/{clk}']['signal']['fit'] for clk in ('raw','skew')})
   if k=='main':
    item['off_ratio']=data['off'][f'1/{r}/sync']['signal']['fit']/h
    errors={}
    for key in ('tiny','small','cell','wide'):
     v=data[key][f'1/{r}/sync']
     errors[key]=v['signal'] and (v['signal']['fit']-h)/h
    item.update(errors=errors,tolerance=.1*offsets['tiny']/abs(errors['tiny']),derivative_ratio=errors['small']/errors['tiny']*.01)
   row[r]=item
  row['clock']={}
  for clock in ('sync','skew','raw','direct'):
   group=[subset[f'1/{r}/{clock}'] for r in radii]
   row['clock'][clock]=dict(false=sum(v['absent'][0] is not None for v in group),
    residual=max(v['residual'] for v in group),detected=sum(v['active'][0] is not None for v in group))
  out[k]=row
 Path('summary.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 data={k:study(k) for k in sys.argv[1:] or keys}
 if not sys.argv[1:]:summary(data)
