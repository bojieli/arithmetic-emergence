from pathlib import Path
from timing import *
s=Path('run.py').read_text().split("if __name__")[0].replace("'shell.cpp'","'peak.cpp'")
exec(s)
(a,t),(b,u)=[targets(*z,560)for z in shells];s,v=[rms(*z)for z in shells]
lagb=1/1200
laga=math.sqrt(a*a+(b*b-lagb*lagb)*v/s)
print(a,b,laga,lagb,t-u,flush=True)
source=Path('shell.cpp').read_text().replace(' double E0=',f' a={a};b={b};if(mode.find("lag")!=string::npos){{a={laga};b={lagb};}}\n double E0=')
Path('peak.cpp').write_text(source)
jobs=[('pk'+m,m,.25,2400,.5,1600,.8,0,t-u) for m in ('freeinner','freeouter','freelaginner','freelagouter','free','freelag','inner','outer','laginner','lagouter')]
for name,m,phase in [('pkfocus','sync',t-u),('pklag','lag',t-u),('pkanti','sync',t-u+math.pi)]:
 jobs.append((name,m,.25,4800,.5,12800,.8,0,phase))
 jobs.append((name+'fine',m,.25,2400,.25,6400,.8,0,phase))
run(jobs)
