from trial import *
def test(n):
 R=random.Random(106135+n)
 rows=[]
 for i in range(36):
  A,B,U=[R.random()*tau for j in range(3)]
  V=U+math.pi/5 if n==60 else 2*A-U-R.uniform(-.55,.55)
  rows.append([A,B,U,V,R.randrange(5*n),1])
 if n in [48,156]:
  raw=array('d',subprocess.check_output([exe,str(n),'1'],input=(''.join(' '.join(map(str,c))+'\n' for c in rows)).encode()))
 out=[[0]*5 for _ in range(3)]
 for i,c in enumerate(rows):
  a,b=divmod(i,6);a-=1;b-=1
  k=i*7*n
  v=[raw[j:j+n] for j in range(k,k+7*n,n)] if n in (48,156) else reduced(n,a,b,c)
  for r,amp in zip(out,[0,1.875e-12,1e-10]):
   t,old,new,cal,m,phi=decode([[x+R.uniform(-amp,amp) for x in f] for f in v])
   if min(a,b)<0:r[4]+=new!=None
   elif new==None:r[3]+=1
   elif t!=((3*b)%5 or 5)+1:r[2]+=1
   elif new!=a*b%5:r[1]+=1
   else:r[0]+=1
 return n,out
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/meet'
 subprocess.run(['c++','-O3','-std=c++17',str(src/'meet.cpp'),'-o',exe],check=True)
 with ThreadPoolExecutor(4) as pool:out=list(pool.map(test,[36,48,156,204,300,1404,60]))
 print(out)
 Path('extra.json').write_text(json.dumps(out,indent=1))
