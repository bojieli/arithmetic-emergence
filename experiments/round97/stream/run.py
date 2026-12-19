from pathlib import Path
import struct
root=Path('../../round96/routing/run.py')
src=root.read_text().rsplit('def score(L):',1)[0]
src=src.replace('round(src[w]*1e10)*1.e-10','((double)(float)src[w]+(double)(float)(src[w]-(double)(float)src[w]))').replace('round(work[w]*1e10)*1.e-10','((double)(float)work[w]+(double)(float)(work[w]-(double)(float)work[w]))')
exec(src)
def timings(L,width,D):
 # D levels to send transverse partial sums. t=1 is ready after D*width+1.
 ready=D*width+1
 size=L//2
 for side in [600,599]:
  # Per-link packet groups for first frame. The t=1 pair from j travels j sites.
  for link in range(1,side+1):
   # Starts at ready+(width-1)*(j-1)+(j-link), stride width.
   start=ready+(width-1)*(link-1)
   end=start+(side-link+1)*width
   assert end<=ready+600*width
 t0=ready+600*width
 # Send the inferred L from the root in either direction in one word.
 # For each inward channel process farthest node at t0+size, then one hop/word.
 # Each inner node can stream after the final word of each outer partial arrives.
 last=0
 for side in [size,size-1]:
  for j in range(side,0,-1):
   start=t0+side+(side-j)*width
   assert start>=t0+j and start>=D*width+1+5*width
   if j<side:assert start==prev+width
   prev=start
   if j==1:last=max(last,start+20*width)
 assert last==t0+size*(width+1)+19*width
 return last
def f32(x):return struct.unpack('f',struct.pack('f',x))[0]
def encode(x,mode):
 if mode==1:return x
 y=f32(x)
 return y if mode==2 else y+f32(x-y)
def reduce(z,k,mode):
 n=len(z);r=n//2
 a=z[r];co=kernel(n,k)
 for start,stop,step in [(0,r,1),(n-1,r,-1)]:
  val=0.
  for i in range(start,stop,step):
   val+=z[i]*co[(i-r)%n]
   val=complex(encode(val.real,mode),encode(val.imag,mode))
  a+=val
 return a*2/n
def stream(frames,mode):
 n,_=detect(frames[:2]+[[0.]*1200]*5)
 if n==None or abs(dft(frames[1],n,3))<.0005 or abs(dft(frames[1],n,4))<.00005:return n,None
 assert n%2==0
 for t,y in enumerate(frames[2:],2):
  z,w=[reduce(y[600-n//2:600+n//2],k,mode) for k in (1,2)]
  if min(abs(z),abs(w))>1e-11 and .8<=abs(z)/abs(w)<=1.25:
   return n,(t,3*round(5*cmath.phase(z*z*w.conjugate())/tau)%5)
 return n,None
def trial(L):
 N=5*L
 f=array('d',subprocess.check_output([exe,str(L),'1']))
 ix=0;out=[]
 for a in range(-1,5):
  for b in range(-1,5):
   p=None if min(a,b)<0 else (next(s for s in range(1,6) if 2*s%5==b)+1,a*b%5)
   for mode in (1,2,3):
    frames=[[]]+[[f[ix+(4*t+mode)*N+(j%N)] for j in range(-600,600)] for t in range(6)]
    n,value=stream(frames,mode)
    out.append(dict(L=L,a=a,b=b,mode=mode,n=n,value=value,p=p,correct=value==p))
   ix+=24*N
 print(L,[sum(r['correct'] for r in out if r['mode']==i) for i in [1,2,3]],flush=True)
 return out
with tempfile.TemporaryDirectory() as d:
 exe,old=build(d)
 lengths=[60,96,120,240,336,396,456,576,144,192,228,288,348,432,540]
 times={n:[timings(n,w,old['depth']) for w in (1,2)] for n in lengths}
 print(times)
 with ThreadPoolExecutor(4) as pool:rows=sum(pool.map(trial,lengths),[])
Path('results.json').write_text(json.dumps(dict(times=times,rows=rows),indent=1))
