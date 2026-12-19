from pathlib import Path
import tempfile,subprocess,json
p=Path('../dynamic')
s=(p/'evolve.cpp').read_text().split(' while(p.read(f)){')[0].replace('scale=mode==1?', 'scale=(mode==1||mode==4)?').replace('(mode==4?160:960)','160')
s+=' while(p.read(f))for(int R:{160,320})for(double h:{.2,.1})for(int m:{1,4})run(p,1,R,h,.8,m,0);assert(id==16);}'
with tempfile.TemporaryDirectory() as d:
 exe=d+'/run'
 subprocess.run(['c++','-std=c++17','-O3','-x','c++','-','-o',exe],input=s,text=True,check=True)
 data=subprocess.check_output([exe],cwd=p,text=True).splitlines()
out={}
for line in data[1:]:
 row=dict(zip(data[0].split(),map(float,line.split())))
 out.setdefault(int(row['id']),[]).append(row)
for j,v in out.items():
 r=v[-1]
 assert r['t']==160 and (r['core']>.98 if r['mode']==1 else r['core']<.20)
 if j%2==0:
  assert v[0]['core']==out[j-1][0]['core'] and v[0]['rms']==out[j-1][0]['rms']
 print(j,r['N'],r['R'],r['h'],r['mode'],r['core'])
for k in range(1,17,8):
 for i in (k,k+1):
  a=[out[j][-1]['core'] for j in range(i,i+8,2)]
  assert max(a)-min(a)<.01
Path('results.json').write_text(json.dumps(out))
