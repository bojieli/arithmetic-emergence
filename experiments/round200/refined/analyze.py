from config import *
from array import array
def unpack(path,length):
 a=array('d')
 with open(path,'rb') as f:a.fromfile(f,length);assert not f.read()
 if sys.byteorder!='little':a.byteswap()
 assert all(isfinite(x) for x in a)
 return a
targets=(0,8,16,24)
def study(key):
 n,d=pairs[key];k=K0/d**2
 dt=.2/d;c=sqrt(.04*(k+25*(1+K0-k)));count=240*d+1
 tags=trials(key);group=162*count
 log=[tuple(map(int,s.split()[1:])) for s in Path(key+'.log').read_text().splitlines() if s.startswith('trial ')]
 assert tags==log
 data=unpack(key+'.bin',group*len(tags))
 flat=json.loads(Path(key+'-flat.json').read_text())
 def tr(m,sign,w,axis,b):
  r=tags.index((m,sign))*group+(w-18)//2*54+axis*27+b//2+13
  return data[r:r+group:162]
 def diff(a,b,fix=True):
  return [(s-t)/(.0004*(soft[i%4] if fix else 1.)) for i,(s,t) in enumerate(zip(a,b))]
 def linear(m,w,fix=True):
  j=(w-18)//2
  return diff([x[j] for x in flat[f'{m}/1']],[x[j] for x in flat[f'{m}/-1']],fix)
 def timing(u,v,w,width,fix=True):
  mid=(w+20)/c
  ids=range(ceil((mid-width)/dt),floor((mid+width)/dt)+1)
  q=[v[i] for i in ids]
  h=[(v[i+1]-v[i-1])/(2*dt) for i in ids]
  z=[u[i]-v[i] for i in ids]
  def dot(p,r):return fsum(a*b for a,b in zip(p,r))
  mu=dot(q,h)/dot(q,q)
  der=[r-mu*a for r,a in zip(h,q)]
  lag=-dot(der,z)/dot(der,der)
  gain=(dot(q,z)+lag*dot(q,h))/dot(q,q)
  rem=[x+lag*a-gain*b for x,a,b in zip(z,h,q)]
  return dict(delay=lag,gain=gain,residual=sqrt(dot(rem,rem)/max(1.e-50,dot(z,z))))
 out={}
 for width,fix,label in [(5,True,'primary'),(4,True,'narrow'),(5,False,'rawclock')]:
  rec={}
  for w in (18,20,22):
   ref=linear(0,w,fix)
   for axis in (0,1):
    for b in range(-26,27,2):
     u=diff(tr(1,1,w,axis,b),tr(1,-1,w,axis,b),fix)
     rec[w,axis,b]=timing(u,ref,w,width)
  row={}
  for a in (0,1):
   def avg(w,b):return .5*(rec[w,a,b]['delay']+rec[w,a,-b]['delay'])
   for b in targets:
    row[f'{a}/{b}']=dict(delay=avg(20,b),angle=c*(avg(20,b+2)-avg(20,abs(b-2)))/4,
       slow=(avg(22,b)-avg(18,b))/4,residual=rec[20,a,b]['residual'],gain=rec[20,a,b]['gain'])
  out[label]=row
 uniform=timing(linear(4,20),linear(0,20),20,5)
 out['flat']=uniform
 if key=='coarse':
  old=unpack('small.bin',301*490*4)
  peak=0
  for mode in (0,1):
   for s in (1,-1):
    for w in (18,20,22):
     for a in (0,1):
      for b in range(-26,27,2):
       x=tr(mode,s,w,a,b)
       j=(mode*2+int(s<0))*301*490+(w-14)//2*70+a*35+b//2+17
       y=old[j:j+490*count:490]
       peak=max(peak,max(abs(u-v) for u,v in zip(x,y))/.0002)
  legacy=json.loads(Path('small.json').read_text())
  errors=[]
  for a in (0,1):
   for b in targets[1:]:
    prev=legacy[f'3/1/{a}/{b}']['20']
    cur=out['primary'][f'{a}/{b}']
    errors.extend(abs(cur[q]/prev[q]-1) for q in ('delay','angle','slow'))
  ctl=timing(diff(tr(4,1,20,0,0),tr(4,-1,20,0,0)),linear(0,20),20,5)
  out['checks']=dict(max_relative=max(errors),raw=peak,
    uniform=ctl['delay']/uniform['delay']-1,
    emitter_alone=max(tr(1,0,20,0,0))/.0002)
  print('validation',out['checks'])
  assert max(errors)<.01 and peak<1.e-7 and abs(out['checks']['uniform'])<.01
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 print(key,'uniform',uniform['delay']*1e6)
 for k,r in out['primary'].items():print(k,*[round(r[q]*1e6,6) for q in ('delay','angle','slow')])
 return out
def summary(data):
 limit=json.loads(Path('limit.json').read_text())['targets']
 metrics={}
 for key,row in data.items():
  d=pairs[key][1]
  ref=data['coarse' if pairs[key][0]==600*d else 'coarse104']['primary']
  rec={}
  for a in (0,1):
   for b in targets:
    tag=f'{a}/{b}'
    dst=limit[str(b)]['fields']['base']
    o={}
    for q in ('delay','angle','slow'):
     if b==0 and q=='angle':continue
     coarse=ref[tag][q];cont=dst['theta' if q=='angle' else q]
     p=cont+(coarse-cont)/d**2
     u=row['primary'][tag][q]
     o[q]=dict(relative=u/coarse,vs_limit=u-cont,interpolation=p,prediction_error=(u-p)/abs(p),
         small_box=data[{1:'coarse104',2:'middle104'}[d]]['primary'][tag][q]/u-1 if pairs[key][0]==600*d else None)
    rec[tag]=o
  metrics[key]=rec
 Path('summary.json').write_text(json.dumps(metrics,indent=1))
if __name__=='__main__':
 data={k:study(k) for k in sys.argv[1:] or pairs}
 if not sys.argv[1:]:summary(data)
