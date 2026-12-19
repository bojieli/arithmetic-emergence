from run import *
src=Path('meet.cpp').read_text().replace('int a=-1;a<5','int a=3;a<4').replace('int b=-1;b<5','int b=4;b<5')
src=src.replace('vector<double> profile(N);','vector<double> profile(X*Y*N);').replace('profile[w]','profile[(x*Y+y)*N+w]').replace('sizeof(double),N','sizeof(double),X*Y*N')
out=[]
with tempfile.TemporaryDirectory() as d:
 exe=d+'/t';Path(exe+'.cpp').write_text(src)
 subprocess.run(['c++','-O3','-std=c++17',exe+'.cpp','-o',exe],check=True)
 for L in (12,24,36,60):
  n=5*L
  z=array('d',subprocess.check_output([exe,str(L),'1']))
  assert len(z)==250*7*n
  hits=[];other=0
  for t in range(4):
   for i in range(250):
    j=(t*250+i)*n
    y=z[j:j+L]
    p,q=[next(coeff(y,L,k)) for k in [1,2]]
    if min(abs(p),abs(q))>1e-11:hits.append([t,i//25,i%25,3*round(5*cmath.phase(p*p*q.conjugate())/tau)%5])
    else:other=max(other,abs(p),abs(q))
  print(L,hits,other)
  out.append(dict(L=L,hits=hits,other=other))
Path('local.json').write_text(json.dumps(out,indent=1))
