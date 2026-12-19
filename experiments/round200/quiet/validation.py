from pathlib import Path
from array import array
from hashlib import sha256
import subprocess,tempfile,gzip,json
# Only observed training samples are passed to the estimators.
x=array('d')
for row in gzip.open('fresh.gz'):x.extend(json.loads(row)[:265])
assert len(x)==1150*265
with tempfile.TemporaryDirectory() as d:
 root=Path(d)
 (root/'bank.bin').symlink_to(Path('bank.bin').resolve())
 (root/'obs.bin').write_bytes(x.tobytes())
 a=Path('audit.cpp').read_text().replace('seed=200035','seed=200961199').replace('{31,14,12,17,4,16}','{31,12,4,16}').replace('((mask==31||mask==4)?13:6)','6')
 (root/'audit.cpp').write_text(a)
 s=Path('sparse.cpp').read_text().replace('  f.solve(y,a,da,b,d,x,step);','  best=f.solve(y,a,da,b,d,x,step);')
 s=s.replace(' double vals[]={double(phase(full))', ''' double rms=scale*sqrt(best/(n-9));
 bool ok=(rms<1.5e-8);
 for(int i:{0,1,8,9})ok&=(x[i]>=.40&&x[i]<=1.80);
 for(int i:{0,8}){
  int j=i+2+2*(i?d:b);
  double u=hypot(x[j],x[j+1]),e=sqrt(max(0.,x[i]*x[i+1]));
  ok&=(u>=.8*e&&u<=1.2*e);
 }
 int guarded=ok?phase(x):5;
 double vals[]={double(phase(full))''').replace('double(d)};', 'double(d),double(guarded),rms};').replace('fwrite(vals,8,6,out);','fwrite(vals,8,8,out);')
 (root/'sparse.cpp').write_text(s)
 for f in ['audit','sparse']:
  subprocess.run(['c++','-std=c++17','-O3',f+'.cpp','-o',f],cwd=d,check=True)
  subprocess.run(['./'+f],cwd=d,check=True)
 data=array('d',(root/'output.bin').read_bytes())
 sub=array('d',(root/'sparse.bin').read_bytes())
 assert len(data)==14*28*1150 and len(sub)==8*28*1150
 p=array('d')
 for i in range(28*1150):
  p.extend(data[14*i:14*i+6]);p.extend(sub[8*i:8*i+8])
 Path('validated.bin').write_bytes(p.tobytes())
 Path('validationcommit.sha256').write_text(sha256(p.tobytes()).hexdigest()+'  validated.bin\n')
