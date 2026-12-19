import json, math
from pathlib import Path
d=json.loads(Path('source.json').read_text())
runs=[(16,16,3),(16,8,3),(16,32,3),(8,32,3)]+[(16,t,j) for t in (16,8) for j in range(3)]
cases=[]
for L,t,j in runs:
 x=next(c for c in d['cases'] if c['index']==j)
 q=x['physical'];k0=2*math.pi*round(q*L*150/(2*math.pi))/(L*150)
 cases.append(dict(x,dilation=L,scale=2,sub=t,rotate=1,k=(q-k0)*L,carrier=k0))
Path('design.json').write_text(json.dumps(dict(params=d['params'],cases=cases),indent=2)+'\n')
s=Path('original.cpp').read_text()
s=s.replace(' for(int m=0;m<=3;m++){',''' for(int sub:{8,16,32})for(int m=0;m<=3;m++)for(int direction:{1,-1}){''')
s=s.replace('  for(int d:{','''  double omega2=alpha*mu/ratio;
  v=direction*v/sqrt(1.-omega2/(4.*sub*sub));
  for(int d:{''')
s=s.replace('cout<<m<<" "','cout<<sub<<" "<<direction<<" "<<m<<" "')
Path('fourier.cpp').write_text(s)
