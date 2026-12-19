from pathlib import Path
import subprocess,tempfile,json
with tempfile.TemporaryDirectory() as t:
 exe=t+'/edges'
 subprocess.run(['c++','-std=c++17','-ffp-contract=off','-O3','edges.cpp','-o',exe],check=True)
 text=subprocess.check_output([exe],text=True)
names='m q pattern loops split_count split mean_split fifth parallelogram raw_gauge centered_gauge raw_curvature centered_curvature height_full height_half shear'.split()
rows=[]
for line in text.splitlines():
 r=dict(zip(names,map(float,line.split())))
 assert r['split_count']==(r['q']!=0)*r['loops']
 assert abs(r['height_full']/r['height_half']-4)<1e-11
 assert (r['split']>.1)==(r['q']!=0 and r['pattern']==0)
 assert r['shear']>.5
 assert max(r[k] for k in names[6:13])<1e-10
 rows.append(r)
print('square count',sum(r['loops'] for r in rows))
for k in names[5:]:print(k,max(r[k] for r in rows))
Path('edges.json').write_text(json.dumps(rows,indent=1)+'\n')
