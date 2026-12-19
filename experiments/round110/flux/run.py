import json,math,tempfile,subprocess
from pathlib import Path
def evaluate(n,m):
 data=[[float(x) for x in row.split()] for row in subprocess.check_output([exe,str(n),str(m)],text=True).splitlines()]
 return [dict(label=label,force=f,exponent=[math.log2(x/y) if x>0 and y>0 else None for x,y in zip(f,f[1:])]) for f,label in zip(data,['2','3','4','5','4/20','4/100','4/400','4/1600','4/100 uniform','detune1','detune2'])]
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/heat'
 subprocess.run(['c++','-std=c++17','-O3','heat.cpp','-o',exe],check=True)
 out={str((n,m)):evaluate(n,m) for n,m in [(6000,12),(12000,12),(24000,12),(24000,24)]}
 v=list(out.values())[-1]
 for i,row in enumerate(v):
  d=i+2 if i<4 else 3
  a=2*math.pi**(d/2)/math.gamma(d/2)
  l=1 if i<4 or i>=9 else [20,100,400,1600,100][i-4]
  scale=3/(4 if l!=1 else d)
  row['ratio']=[x*(.20890894205034952+25)*scale*a*r**(d-1)*l for x,r in zip(row['force'],[20,40,80,160,320,640])]
  print(row['label'],[round(x,5) if x!=None else None for x in row['exponent']],round(row['ratio'][3],6))
 print('uniform',max(abs(x*75/y-1) for x,y in zip(v[8]['force'],v[1]['force'])))
 for z in list(out.values())[:-1]:
  print('difference',max(abs(x['force'][j]/y['force'][j]-1) for x,y in zip(z,v) for j in range(3,5)))
 Path('results.json').write_text(json.dumps(out,indent=1))
