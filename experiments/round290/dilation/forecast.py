from pathlib import Path
import json,subprocess,tempfile,math
d=json.loads(Path('source.json').read_text());p=d['params'];a={}
with tempfile.TemporaryDirectory() as path:
 cmd=path+'/fourier'
 subprocess.run(['c++','-std=c++17','-O3','fourier.cpp','-o',cmd],check=True)
 pars=[96,2048,p['alpha'],p['beta'],p['rho'],p['W'],p['mu1'],2*p['emission'][1][0]/p['W']]
 records=subprocess.check_output([cmd],input=' '.join(map(str,pars))+'\n',text=True)
 for z in records.splitlines():
  sub,sg,j,r,x,y,k=z.split()
  a[int(sub),int(sg),int(j),int(r)]=dict(full=float(x),blend=float(y),D=float(k))
out=[]
for sub in (8,16,32):
 for j in range(4):
  w=next(x['omega'] for x in d['cases'] if x['index']==j)
  R=1/math.sqrt(1-w*w/(4*sub*sub));g=1/(1-p['alpha']*p['mu2']/(4*sub*sub))
  for st in (-30,-24,24,30):
   b=a[sub,1,j,st];c=a[sub,-1,j,st]
   for law in ('full','blend'):
    out.append(dict(sub=sub,index=j,d=st,law=law,complete=.25*g*((1+R)**2*b[law]+(1-R)**2*c[law]),path=b[law],D=b['D']))
Path('predictions.json').write_text(json.dumps(out,indent=2)+'\n')
