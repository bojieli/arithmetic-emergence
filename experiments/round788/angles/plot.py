from score import *
import os,json
root=Path.cwd()
data=[]
for law,label,v,color in [('xy','Repeated XY',.739785922786,'#ba4a22'),('rotor','Balanced rotor',.716661455364,'#7444bb'),('tour','Balanced tour',.715473904159,'#087a79'),('uniform','Uniform',c,'#465b72')]:
 os.chdir(root if law in ['xy','rotor'] else root/'../../round772/angles')
 traces={}
 for dr in ['1','2']:
  t,H,_=read(law,'.04',dr)
  for q in [.1,.5,.9]:
   arr,_=onset(t,H,q)
   fit=np.polyfit(R,arr,1)
   assert np.isfinite(fit).all() and np.all(fit[0]>0)
   traces[dr+str(int(q*100))]=(1/fit[0]).tolist()
 data.append([label,v,color,traces])
os.chdir(root)
Path('directions.html').write_text(Path('template.html').read_text().replace('DATA_HERE',json.dumps(data,allow_nan=False)).replace('C_HERE',str(c)))
