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
 flat=json.loads(Path(('coarse' if d==1 else 'middle')+'-flat.json').read_text())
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
 if key=='matched1':
  peak=0.
  for mode in (0,4):
   for sign in (1,-1):
    for j,w in enumerate((18,20,22)):
     ref=[row[j] for row in flat[f'{mode}/{sign}']]
     for a in (0,1):
      for b in range(-26,27,2):
       peak=max(peak,max(abs(x-y) for x,y in zip(ref,tr(mode,sign,w,a,b)))/.0002)
  ctl=timing(diff(tr(4,1,20,0,0),tr(4,-1,20,0,0)),linear(0,20),20,5)
  out['checks']=dict(raw=peak,uniform=ctl['delay']/uniform['delay']-1,absent=max(tr(1,0,20,0,0))/.0002)
  print('validation',out['checks'])
  assert peak<1.e-7 and abs(out['checks']['uniform'])<.01
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 return out

def compare(key,v):
 d=int(key[-1])
 old=json.loads(Path(('coarse' if d==1 else 'middle')+'-orig.json').read_text())['primary']
 pred=json.loads(Path('prediction.json').read_text())
 out={}
 for tag,row in v['primary'].items():
  b=tag.split('/')[1]
  q='delay' if b=='0' else 'angle'
  z='delay' if b=='0' else 'theta'
  if key[:-1]=='flat':expected=0.
  else:expected=pred['r1-.1' if key[:-1]=='matched' else 'r2-.1']['fields'][b]['base'][z]
  out[tag]=dict(observed=row[q],reference=old[tag][q],ratio=row[q]/old[tag][q],strict=expected,narrow=v['narrow'][tag][q])
  print(key,tag,*[round(x,8) for x in (row[q]*1.e6,out[tag]['ratio'],expected*1.e6)])
 Path(key+'-comparison.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or pairs:compare(key,study(key))
