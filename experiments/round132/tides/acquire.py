from pathlib import Path
from array import array
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp,tempfile,sys,json
def groups():
 for q in [1,-1,0]:
  jobs=[]
  for a in range(-1,5):
   for b in range(-1,5):
    jobs.append((a,b,0,.001,.05,32))
    if q==1 and min(a,b)>=0:
     jobs.extend([(a,b,0,0,.05,32),(a,b,1,.001,.05,32),(a,b,0,.001,0,32)])
  yield 20,q,jobs
 for L,n in [(40,32),(80,32),(80,64),(160,64)]:
  yield L,1,[(2,b,0,.001,.05,n)for b in range(5)]
def run(job):
 L,q,js=job
 inp=f'{L} {q} {len(js)}\n'+''.join(' '.join(map(str,j))+'\n' for j in js)
 return sp.check_output([exe],input=inp.encode())
if __name__=='__main__':
 s=Path('../../round131/hidden/field.cpp').read_text().replace('double env=L==1?1.:1+.25*cos(dx*j);','double env=1;').replace('cos(delta*mod(w+shift))','cos(delta*mod(w+shift)+dx*j)').replace('t<=4*n','t<=2*n+2').replace('if(t==0||t==n||t==2*n||t==4*n)sample();','sample();')
 # Emit only first harmonics. Use compensated precision in the spatial average.
 s=s.replace('weight(u);\n  for(int h','weight(u);long double a1[8]={};\n  for(int h').replace('fwrite(v,8,4,stdout);\n  }','''for(int k=0;k<4;k++){a1[k*2]+=v[k]*cosl(2*acosl(-1.L)*h/L);a1[k*2+1]+=v[k]*sinl(2*acosl(-1.L)*h/L);}
  }
  for(long double t:a1){double z=2*t/L;fwrite(&z,8,1,stdout);}''')
 with tempfile.TemporaryDirectory()as d:
  exe=d+'/test'
  sp.run(['c++','-O3','-std=c++17','-x','c++','-','-o',exe],input=s,text=True,check=True)
  with ThreadPoolExecutor(4)as pool:raw=b''.join(pool.map(run,groups()))
 v=array('d',raw)
 assert len(v)==sum(8*(2*j[-1]+3)for L,q,js in groups()for j in js)
 if sys.byteorder!='little':v.byteswap()
 Path('records.bin').write_bytes(v.tobytes())
