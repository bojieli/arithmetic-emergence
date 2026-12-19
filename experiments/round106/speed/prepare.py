from pathlib import Path
import json,sys
src=Path('../../round100/scattering')
sys.path.insert(0,str(Path('../../round96/core').resolve()))
from jobs import job
cases=[]
for amp in [.2,70]:
 c=job(True,.10,9.5,amp,500,1200,3840)
 c['shift']=0;cases.append(c)
Path('cases.json').write_text(json.dumps(cases,indent=1)+'\n')
def adapt(s):
 for a,b in [(2560,3840),(2456,3684),(2360,3540),(2256,3384),(2160,3240)]:s=s.replace(str(a),str(b))
 return s
Path('matter.cu').write_text(adapt((src/'matter.cu').read_text()))
Path('launch.py').write_text((src/'launch.py').read_text().replace('[0,1,2,3,4,5,6,7]','[0,1]'))
s=adapt((src/'run.py').read_text()).replace('len(obs)==67','len(obs)==100').replace('/80','/120')
s=s.split('def main():')[0]+'''def main():
 r={i:analyze(i) for i in (0,1) if Path(f'packet{i}.txt').exists()}
 out=dict(runs=r)
 if 1 in r:out['passes']=r[0]['weak'] and r[1]['passed']
 for i,a in r.items():print(i,a['checks'],a['weak'],a['minimum'],a['worst'],a['final_ratios'])
 Path('results.json').write_text(json.dumps(out,indent=2)+'\\n')
if __name__=='__main__':main()
'''
Path('run.py').write_text(s)
