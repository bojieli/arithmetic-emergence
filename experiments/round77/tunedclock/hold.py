from prospective import *
import launch
def main():
 for line in Path('hold.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 launch.remote=launch.remote.replace(Path('clock.cu').read_text(),Path('mode.cu').read_text())
 rows=[]
 assert json.loads(Path('holdout.json').read_text())==specs()
 for i,a in enumerate(specs(),19):
  c,p=a['c'],a['p']
  file=Path(f'packet{i}.txt');rawfile=Path(f'extended{i}.txt')
  if '--generate' in sys.argv and not rawfile.exists():
   launch.run(i,c);file.rename(rawfile)
  if not rawfile.exists():continue
  raw=rawfile.read_text().splitlines()
  file.write_text(''.join(' '.join(v.split()[:16])+'\n' for v in raw))
  z=score(i,c)
  vals=[list(map(float,v.split()[16:])) for v in raw]
  assert all(len(v)==4 for v in vals)
  for key,j in [('counter_energy',0),('action',1)]:
   x=[t[j] for t in vals]
   f=[t[j+2]/t[j] for t in vals]
   z[key]=dict(initial=x[0],end=x[-1],rel_excursion=max(abs(v/x[0]-1) for v in x),min_frac=min(f),final_frac=f[-1])
  z['prediction']=p;z['speed_error']=z['track']['v']-p['v'];z['rate_error']=z['clock']['w']/p['rate']-1
  z['holdout_pass']=z['localized'] and z['transport'] and z['clock']['turns']>=3 and z['clock']['min_amp']>=.1 and z['clock']['max_step']<.9*pi and abs(z['speed_error'])<.005 and abs(z['rate_error'])<.01
  print(i,z['holdout_pass'],z['speed_error'],z['rate_error'],z['counter_energy'],z['action'],flush=True)
  rows.append(z)
 if len(rows)==6:Path('prospective.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
