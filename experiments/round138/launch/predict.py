import tempfile,subprocess
from analyze import *
with tempfile.TemporaryDirectory()as temp:
 exe=temp+'/test'
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','predict.cpp','-o',exe],check=True)
 ans=[]
 for i in [0,6]:
  job=jobs[i];d=job['d'];old=archive[i][3]
  new=[x[1]for x in data[1,2,i,True][1][::2]]
  inp=' '.join(map(str,[d,*job['p']]))+'\n'
  lines=subprocess.check_output([exe],input=inp,text=True).splitlines()
  for l,line in enumerate(lines):
   x=list(map(float,line.split()));z=old if l<2 else new
   vel=lambda y:[(b-a)/(.2*speed(d))for a,b in zip(y,y[1:])]
   v=vel(x);bad=[j for j,s in enumerate(v)if abs(s)>=1]
   row=dict(d=d,case=l,bad=bad,top=max(v),low=min(v),position_err=max(abs(a-b)for a,b in zip(x,z)),velocity_err=max(abs(a-b)for a,b in zip(vel(z),v)))
   print('spectral',row);ans.append(row)
Path('predict.json').write_text(json.dumps(ans,indent=1))
