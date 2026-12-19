from late import *
import cmath
from score import decode
def rawfields(t,job):
 src=Path('sim.cpp').read_text()
 src=src.replace('double target[8],tol;for(double &t:target)cin>>t;cin>>tol;','')
 src=src[:src.index('  Z kernel')]+'''  for(int n=0;n<=797;n++){
   for(int k=0;k<9;k++){
    int ix=k<5?id(k,0,0,0):id(0,k-4,0,0);
    fwrite(u.data()+ix,8,25,stdout);
   }
   if(n==797)break;
 '''+src[src.index('   double gn=g[n%4]'):src.index('  cout<<at')]+''' }
 }
 '''
 exe=t+'/view'
 subprocess.run(['c++','-std=c++17','-O3','-I.','-x','c++','-','-o',exe],input=src,text=True,check=True)
 import array
 v=array.array('d',subprocess.check_output([exe,'8'],input=(' '.join(map(str,job[1:]))+'\n').encode()))
 assert len(v)==798*225
 return [v[n*225:n*225+225] for n in range(798)]
def project(frame,site,m=0,k=1):
 return sum(frame[25*site+5*w+z]*cmath.exp(-1j*math.tau*(m*z+k*w)/5)for w in range(5)for z in range(5))*.08
with tempfile.TemporaryDirectory()as t:
 j=next(design())[1]
 field=rawfields(t,j)
 trace=[sum(project(f,i)for i in range(5))*.2 for f in field]
 powers=[sum(abs(project(field[-1],i,m,k))**2 for i in ([0,5,6,7,8] if k else range(5)))for m in [1,2]for k in [0,1]]
 cfg=json.load(open('short.json'));cfg['100']=json.load(open('config.json'))['w']
 exe=t+'/late'
 subprocess.run(['c++','-I.','-std=c++17','-O3','-x','c++','-','-o',exe],input=latesource(),text=True,check=True)
 starts=[0,5,6,405,406,605,606,797,798]
 rows=execute(exe,[('test',[s]+j[1:])for s in starts])
 for s,r,n in zip(starts,rows,[100,100,50,50,25,25,0,0,-1]):
  if n<0:assert len(r)==4;continue
  assert len(r)==12 and r[:2]==[797,n]
  calc=0j if n==0 else sum(w*x for w,x in zip(cfg[str(n)],trace[797-8*(n-1)::8],strict=True))
  err=abs(complex(*r[2:4])-calc)
  powererr=max(abs(v-w)for v,w in zip(powers,r[4:8]))
  print('start,samples,filter difference,power difference',s,n,err,powererr)
  assert err<1e-12 and powererr<1e-13
