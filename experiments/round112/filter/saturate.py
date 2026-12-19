from concurrent.futures import ThreadPoolExecutor
import subprocess,tempfile,json
from pathlib import Path
src=Path('probe.cpp').read_text().replace('if(kind==0||kind==3)','if(kind==0||kind>=3)').replace('for(int i=0;i<n;i++)c[i]=s[i]*v[i];','''double cap=pow(4.,kind-5);
  for(int i=0;i<n;i++){
   double h=kind>=4?1/sqrt(1+s[i]*s[i]/(cap*cap)):1.;
   s[i]*=h;pweight[i]=h*h*h;c[i]=s[i]*v[i];
  }''').replace('V w,s','V pweight,w,s').replace('links(n),w(n)','links(n),pweight(n),w(n)').replace('m[i]=v[i]*','m[i]=pweight[i]*v[i]*').replace('k=0;k<4;k++','k=4;k<9;k++')
def job(case):
 data=[[float(x) for x in line.split()] for line in subprocess.check_output([exe,*map(str,case)],text=True).splitlines()]
 return dict(case=case,data=data)
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/test'
 Path(exe+'.cpp').write_text(src)
 subprocess.run(['c++','-O3','-std=c++17',exe+'.cpp','-o',exe],check=True)
 checks=subprocess.check_output([exe],text=True)
 print(checks)
 cases=[(400,k,.001,e,400)for e in [70,35] for k in range(4,9)]+[(800,k,g,70,1600)for k in [0,1,2,4,5,6,7,8]for g in ([0] if not k else [.001,-.001])]
 with ThreadPoolExecutor(4) as pool:
  results=[]
  for r in pool.map(job,cases):
   results.append(r)
   d=r['data'];print(*r['case'],len(d)-1,round(max(x[1] for x in d),4),max(abs(x[2]) for x in d),d[-1][4],flush=True)
 Path('saturation.json').write_text(json.dumps(dict(checks=checks,records=results)))
