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
 if key=='validation':
  ref=unpack('coarse.bin',len(data))
  raw=max(abs(x-y) for x,y in zip(data,ref))/.0002
  old=json.loads(Path('coarse.json').read_text())['primary']
  peak=max(abs(q[z]/old[k][z]-1) for k,q in out['primary'].items() if not k.endswith('/0') for z in ('angle','delay','slow'))
  print('validation',raw,peak)
  assert raw<1.e-7 and peak<.01
  out['checks']=dict(raw=raw,relative=peak)
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 return out
def metrics(latest):
 s=json.loads(Path('fine104.json').read_text())['primary']
 m=json.loads(Path('middle.json').read_text())['primary']
 f=json.loads(Path('prediction.json').read_text())
 out={}
 for k,v in latest['primary'].items():
  b=k.split('/')[1]
  row={}
  for q in ('delay','angle','slow'):
   if q=='angle' and b=='0':continue
   name='theta' if q=='angle' else q
   def theory(d):return f[f'r{d}-.1']['fields'][b]['base'][name]
   a=theory(3)
   h=v[q]
   row[q]=dict(value=h,forecast=a,rel=(a-h)/abs(h),correct=h*a>0,
    error_change=abs((a-theory(2))/(h-m[k][q])-1),size=(s[k][q]-h)/abs(h),window=(latest['narrow'][k][q]-h)/abs(h))
  out[k]=row
  print(k,'center' if b=='0' else 'angle',row['delay' if b=='0' else 'angle'])
 Path('summary.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or pairs:
  u=study(key)
  if key=='fine':metrics(u)
