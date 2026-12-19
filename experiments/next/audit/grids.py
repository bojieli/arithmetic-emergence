"""Refinement experiment reusing the archived solver without changing it."""
from audit import root,read
import subprocess,tempfile,pathlib,csv,io,json
rows=read('pump.csv')
jobs=[]
for i,r in enumerate(rows):
    if r['group']=='mixed' or (r['group']=='gap' and r['offset'] in ['0.99','1.01']):
        for n in ([512,1024,2048] if r['group']=='gap' else [256]):
            jobs.append((i,' '.join([r[k] for k in ('a','b','c','d','offset','warp','T')]+[str(n),r['steps'],'0'])))
with tempfile.TemporaryDirectory() as tmp:
    exe=pathlib.Path(tmp)/'orig'
    subprocess.run(['clang++','-O3','-std=c++17',str(root/'../../pump/pump.cpp'),'-o',str(exe)],check=True)
    text=subprocess.run([exe],input=''.join(x+'\n' for _,x in jobs),text=True,capture_output=True,check=True).stdout
refined=[]
for (i,_),r in zip(jobs,csv.DictReader(io.StringIO(text))):
    refined.append(dict(index=i,group=rows[i]['group'],N=int(r['N']),offset=float(r['offset']),q=float(r['Q']),diff=float(r['Q'])-float(rows[i]['Q']),det=int(rows[i]['det'])))
assert len(refined)==len(jobs)
mixed=[x for x in refined if x['group']=='mixed']
print('mixed',max(mixed,key=lambda a:abs(a['diff'])),max(mixed,key=lambda a:abs(a['q']-a['det'])))
print('gap',[x for x in refined if x['group']=='gap'])
(root/'grids.json').write_text(json.dumps(refined,indent=2)+'\n')
