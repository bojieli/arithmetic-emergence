from pathlib import Path
from array import array
import subprocess,sys,json,tempfile
def groups():
 for L,q in [(20,1),(20,-1),(20,0),(40,1)]:
  jobs=[]
  for a in range(-1,5):
   for b in range(-1,5):
    for tag,amp in [('local',0),('array',.002)]:
     jobs.append((tag,a,b,0,.001,.05,32,amp,0))
     if L==20 and q==1:
      if min(a,b)>=0:jobs.append((tag+'-off',a,b,0,0,.05,32,amp,0))
      jobs.append((tag+'-shift',a,b,1,.001,.05,32,amp,0))
      jobs.append((tag+'-bare',a,b,0,.001,0,32,amp,0))
    if L==20 and q==1:
     jobs.append(('array-false',a,b,0,.001,.05,32,.002,1))
     for amp in [.00002,.0002,.02]:jobs.append(('vary',a,b,0,.001,.05,32,amp,0))
  yield (L,q),jobs
def source():
 s=Path('base.cpp').read_text()
 s=s.replace('int n){\n  g=gamma;','int n,double amp,int mis){\n  g=gamma;')
 s=s.replace('double env=L==1?1.:1+.25*cos(dx*j);','double env=1;\n   double chi=(q&&y)?(sqrt(5.)-1)/4:1.;\n   double wave=amp*chi*cos(delta*mod(q?2*(z-q*x*y):2*z+y));')
 s=s.replace('cos(delta*mod(w+shift))','cos(delta*mod(w+shift)+j*dx)+wave*cos(j*dx+delta*mis)')
 s=s.replace('t<=4*n','t<=2*n+4').replace('t==0||t==n||t==2*n||t==4*n','t==0||abs(t-2*n)==4||t==2*n')
 s=s.replace('double K=0,G=0,F=0,M=0;','double K=0,G=0,F=0,M=0,re=0,im=0;').replace('K+=y*y/2;', 'K+=y*y/2;re+=2*x*cos(delta*(i/5%5));im-=2*x*sin(delta*(i/5%5));')
 s=s.replace('double v[4]={K/N,G/N,M/N,F/N};','double v[6]={K/N,G/N,M/N,F/N,re/N,im/N};').replace('fwrite(v,8,4','fwrite(v,8,6')
 s=s.replace('int a,b,k,n;double g,mu;', 'int a,b,k,n,mis;double g,mu,amp;').replace('%lf%d",&a,&b,&k,&g,&mu,&n)!=6','%lf%d%lf%d",&a,&b,&k,&g,&mu,&n,&amp,&mis)!=8').replace('m.run(a,b,k,g,mu,n);','m.run(a,b,k,g,mu,n,amp,mis);')
 return s
if __name__=='__main__':
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/test'
  Path(t+'/main.cpp').write_text(source())
  subprocess.run(['c++','-std=c++17','-O3',t+'/main.cpp','-o',exe],check=True)
  for group,jobs in groups():
   inputs=' '.join(map(str,(*group,len(jobs))))+'\n'+''.join(' '.join(map(str,j[1:]))+'\n' for j in jobs)
   v=array('d',subprocess.check_output([exe],input=inputs.encode()))
   assert len(v)==len(jobs)*24*group[0]
   raw.extend(v);print(group,len(jobs),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('records.bin').write_bytes(raw.tobytes())
