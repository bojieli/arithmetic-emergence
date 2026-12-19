from pathlib import Path
import json
src=Path('../../round97/translation')
s=(src/'matter.cu').read_text().replace('3616','7232').replace('1808','3616')
s=s.replace('int tick,int mode){','int tick,int mode,double last){').replace('w+.2*tick','w-last')
s=s.replace('clip3((r-35)/13)+clip3((z-60)/32)','clip3((r-20)/28)+clip3((z-39)/51)')
s=s.replace('exp(-2*b)','exp(-.02*b)').replace('2*fmax(r,z)/c.width','fmax(r,z)/c.width')
s=s.replace('(c,u,p,B,t,id);','(c,u,p,B,t,id,last);')
assert '.02*b' in s and 'w-last' in s and '7232' in s and '(r-20)' in s
Path('matter.cu').write_text(s)
Path('launch.py').write_text((src/'launch.py').read_text().replace('supplement.sha256','test.sha256').replace('[1,2,0]','[0,1]'))
cases=json.loads((src/'cases.json').read_text())
for c in cases:c['steps']=14464
Path('cases.json').write_text(json.dumps(cases,indent=1)+'\n')
