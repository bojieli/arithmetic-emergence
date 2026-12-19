from run import *
import subprocess,tempfile
def grid(rows):
 text=''
 for r in rows:
  text+=' '.join(map(str,[r['m'],r['bx'],r['bw'],r['speed'],r['width'],r['previous'][1],r['amp'],K,C0,*r['cell']]))+'\n'
 with tempfile.TemporaryDirectory() as p:
  exe=p+'/grid'
  subprocess.run(['c++','-O3','-std=c++17','grid.cpp','-o',exe],check=True)
  out=subprocess.run([exe],text=True,input=text,capture_output=True,check=True).stdout
 answers=[list(map(float,t.split())) for t in out.splitlines()]
 assert len(rows)==len(answers)
 out=[]
 for r,a in zip(rows,answers):
  ref=load(r['i'])[0]
  out.append([abs(x/y-1) for x,y in zip(a,ref[5:8])])
 return [max(x) for x in zip(*out)]
def audit(d):
 rows=d['data']
 def maximum(k):return max(abs(r[k]) for r in rows)
 checks=dict(launch_T_Tc_action=grid(rows),matches=sum(r['match'] for r in rows),speed_error=max(abs(r['vacuum_speed']-r['target']) for r in rows),action=maximum('action_variation'),odd=maximum('signed'),odd_phase=maximum('signed_phase_peak'),vacuum_x=maximum('vacuum_max_x'),projection_min=min(r['projection_min'] for r in rows),weight_gap=max(abs(r['Tc']/r['T']-1) for r in rows))
 def extrema(q):return [min(q),max(q)]
 for pair in ['harmonic','branch']:
  q=[r for r in d['pairs'] if r['tag']=='primary' and r['pair']==pair]
  if not q:continue
  checks[pair]=dict(n=len(q),speed_gap=max(v['speed_gap'] for v in q),path_gap=max(v['path_gap'] for v in q))
  for key in ['raw','T','Tc','dispersion']:
   checks[pair][key]=extrema([v['ratio'][key] for v in q])
  checks[pair]['incompatible']=sum(v['ratio']['T']>1.5 or v['ratio']['T']<2/3 for v in q)
 for key in ['relative','energy_relative','energy_variation','action_variation','signed']:
  if d['nonlinear']:checks['full_'+key]=max(abs(r[key]) for r in d['nonlinear'])
 # Difference of fits on both independent signed trials and the no-drive trace.
 def computeB(i):
  data=load(i)
  def slope(q):return statistics.linear_regression([v[1]*.2 for v in q],[v[8] for v in q]).slope
  return slope(data[:11])-slope(data[-11:])
 def direct(r):
  a,b,c=map(computeB,r['ids']);return .5*(b+c)-a
 checks['diffB']=max(abs(direct(r)-r['B']) for r in rows)
 assert max(checks['launch_T_Tc_action'])<2.e-8 and checks['diffB']<1.e-16
 return checks
if __name__=='__main__':
 d=score(True) if '--partial' in sys.argv else json.loads(Path('results.json').read_text())
 z=audit(d);print(json.dumps(z,indent=2))
 if '--partial' not in sys.argv:Path('audit.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
