from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,tempfile,subprocess
src=Path('../../round112/filter/probe.cpp').read_text()
start=src.index('  filtr(w,v)')
stop=src.index('  return pot;',start)
src=src[:start]+'''  double cap=pow(4.,kind-5);
  for(int i=0;i<n;i++){
   double h=1/sqrt(1+s[i]*s[i]/(cap*cap));
   s[i]*=h;b[i]=h*h*h;
  }
  double pot=0;Q=0;
  for(int i=0;i<n;i++){
   double edge=0,z=0;
   for(int k=0;k<12;k++){
    int j=links[i][k];double dw=w[i]-w[j],wt=k<6?K:1.;
    edge+=.5*wt*dw*dw;
    z+=wt*(s[i]+s[j])*dw;
    if(j>i)pot-=.5*g*wt*dw*dw*(s[i]+s[j]);
   }
   m[i]=b[i]*edge;
   Q+=m[i];
   v[i]=z;
  }
  avg(m,d);lap(d,l);avg(v,a);
  for(int i=0;i<n;i++)f[i]=g*(d[i]-l[i]/C+v[i]-a[i]);
'''+src[stop:]
src=src.replace('k=0;k<4;k++','k=5;k<8;k++')
def job(case):
 rows=[list(map(float,t.split())) for t in subprocess.check_output([exe,*map(str,case),'1600'],text=True).splitlines()]
 return dict(case=case,data=rows)
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/test'
 Path(exe+'.cpp').write_text(src)
 subprocess.run(['c++','-O3','-std=c++17',exe+'.cpp','-o',exe],check=True)
 checks=subprocess.check_output([exe],text=True)
 print(checks)
 cases=[(800,k,g,e) for e in [70,35] for k in [5,6,7] for g in ([0,.001,-.001] if k==5 else [.001])]
 with ThreadPoolExecutor(4) as pool:
  results=[]
  for r in pool.map(job,cases):
   results.append(r)
   d=r['data'];print(*r['case'],len(d)-1,max(x[1] for x in d),min(x[3] for x in d),d[-1][4],flush=True)
 Path('results.json').write_text(json.dumps(dict(checks=checks,records=results)))
