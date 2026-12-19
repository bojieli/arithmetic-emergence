from pathlib import Path
from array import array
import tempfile,subprocess as sp,json
source=Path('move.cpp').read_text().replace('  if(n==nt/4||n==nt){read(n,12);read(n,20);if(n==nt)break;}','''
  if(n==0||n==1||n==nt){
   for(int i=0;i<25;i++)for(int w=0;w<=2*B;w++)for(int z=0;z<5;z++){
    double v=u[w][i*5+z]*g[n%4];fwrite(&v,8,1,stdout);
   }
   if(n==nt)break;
  }''')
s=Path('../../round129/joint/joint.cpp').read_text()
s=s[:s.index('  double peak=0;')]+'''  if(fread(p.data(),8,VOL,stdin)!=VOL || fread(u.data(),8,VOL,stdin)!=VOL)abort();
  for(int n=1;n<=end;n++){
   if(n==end){fwrite(u.data(),8,VOL,stdout);break;}
'''+s[s.index('   avg(u,m);'):s.index('int main()')]+'''int main(int argc,char**argv){int n=atoi(argv[1]),law=atoi(argv[2]);Graph m(0,n,1);m.run(2,2,4,law,0,.001,.1,80);}'''
checks=[]
with tempfile.TemporaryDirectory()as tmp:
 for code,name in [(source,'d'),(s,'c')]:
  sp.run(['c++','-O3','-std=c++17','-x','c++','-','-o',tmp+'/'+name],input=code,text=True,check=True)
 for law in (0,1):
  raw=sp.check_output([tmp+'/d','4','1','2','2','1',str(law),'.001'])
  n=len(raw)//(8*125*3)
  block=n*125*8
  result=array('d',sp.check_output([tmp+'/c',str(n),str(2*law)],input=raw[:2*block]))
  ref=array('d',raw[2*block:])
  b=n//2
  err=max(abs(a-y) for i,(a,y) in enumerate(zip(ref,result)) if abs(i//5%n-b)<=110)
  print(law,n,err)
  assert err<1e-12
  checks.append(err)
Path('checks.json').write_text(json.dumps(checks))
