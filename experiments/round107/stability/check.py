from pathlib import Path
import json,math,subprocess,tempfile
cases=json.loads(Path('results.json').read_text())['cases']
ref=next(o for o in cases if o['kind']==1 and o['phi']==.04)
def cpp(d,key,src,args=''):
 p=Path(d)/key
 f=Path(d)/(key+'.cpp');f.write_text(src)
 subprocess.run(['c++','-O3','-std=c++17',f,'-o',p],check=True)
 return [list(map(float,line.split())) for line in subprocess.check_output([p],input=args,text=True).splitlines()]
with tempfile.TemporaryDirectory() as tmp:
 raw=cpp(tmp,'direct',Path('direct.cpp').read_text())
 assert len(raw)==32
 print('direct',max(r[6] for r in raw),flush=True)
 assert max(r[6] for r in raw)<1e-6
 s=Path('series.cpp').read_text().split('int main(')[0]+Path('neutral.cpp').read_text()
 neutral=cpp(tmp,'neutral',s,f"{ref['carrier']} {ref['mean']}\n")
 print('neutral',neutral,ref['neutral'][5])
 errors=[r[1]/ref['neutral'][5][i+1]-1 for i,r in enumerate(neutral)]
 print('relative',errors)
 Path('check.json').write_text(json.dumps(dict(direct=raw,neutral=neutral,errors=errors),indent=1,allow_nan=False)+'\n')
