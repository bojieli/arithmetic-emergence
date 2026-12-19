from fresh import *
from score import e,delta,nearest,library,levels,theta
def design2():
 rng=random.Random(65097181)
 v=design()
 for row in v:
  row[4]=-1;row[7]=1997;row[9:11]=[rng.uniform(-math.pi,math.pi)for i in range(2)]
 rng.shuffle(v);return v
def acquire():
 with tempfile.TemporaryDirectory()as t,open('reverse.bin','wb')as f:
  exe=compile(t);jobs=design2()
  for i in range(0,len(jobs),25):
   args=''.join(' '.join(map(str,b))+'\n'for b in jobs[i:i+25])
   raw=array.array('d',subprocess.check_output([exe],input=args.encode()))
   assert len(raw)==25*2501
   for j in range(25):
    base=j*2501
    for k in range(base,base+2500,10):f.write(raw[k:k+2].tobytes())
    f.write(raw[base+2500:base+2501].tobytes())
def report():
 from longscore import readframes
 w=json.load(open('long.json'))['250']['w']
 errors=[];peak=[];row=[]
 for (z,p),j in zip(readframes('reverse.bin',250),design2(),strict=True):
  peak.append(p)
  y=sum(h*x for h,x in zip(w,z))/(.032*.01)
  a,b,c,d=j[:4];m=j[6]if j[8]else 0
  s=(-a*b%5,-c*d%5)
  if m==15:errors.append(abs(y-library[s]))
  for k in [0,1]:
   r=y*e(k);pa=nearest(r,library);di=nearest(abs(r),levels)
   t=tuple((v+k)%5 for v in s)if m==15 else None
   td=(s[0]-s[1])%5 if m==15 else None
   row.append((k,m,pa==t,di==td,pa==None,di==None))
 print('count, peak, maximum normalized error',len(peak),max(peak),max(errors))
 for k in [0,1]:
  for m in [15,14,13,11,7,0]:
   u=[r for r in row if r[0:2]==(k,m)]
   print(k,m,len(u),*[sum(r[i]for r in u)for i in range(2,6)])
if __name__=='__main__':
 if '--fresh' in sys.argv:acquire()
 report()
