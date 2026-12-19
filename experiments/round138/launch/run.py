from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,tempfile
prior=Path('../../round137/gainclock')
source=Path('../../round134/clock/wave.cpp').read_text()
source=source.replace('void observe(',Path('prepare.inc').read_text()+'\nvoid observe(')
source=source.replace(' vector<Row>u(N)',' auto P=prepare(a,shape,1),Q=prepare(b,shape,2);\n vector<Row>u(N)').replace('z*a.quad*a.psi[l]+w*b.quad*b.psi[l]','P[i]*a.psi[l]+Q[i]*b.psi[l]')
source=source.replace(' D=atoi(argv[1]);',' launch=atoi(argv[9]);pad=atoi(argv[10]); D=atoi(argv[1]);')
jobs=json.loads((prior/'results.json').read_text())
def cases():
 for mode,pad in [(1,2),(2,2),(3,2),(0,2),(1,4)]:
  for i,j in enumerate(jobs):
   if (mode==0 or pad==4) and not (j['gamma']==.25 and j['amp']==.25):continue
   if mode in [2,3] and j['gamma']==.001:continue
   for move in (True,False):yield (mode,pad,i,move)
def run(job):
 mode,pad,i,move=job
 j=jobs[i];d=j['d'];ps=j['p'] if move else [0,0]
 args=[d,j['box'],j['R'],j['shape'],j['amp'],j['gamma'],*ps,mode,pad]
 x=subprocess.run([exe,*map(str,args)],capture_output=True,text=True,check=True)
 diag=[list(map(float,row.split()))for row in x.stderr.splitlines()]
 traces=[list(map(float,row.split()))for row in x.stdout.splitlines()]
 assert len(traces)==482 and len(diag)==2
 print(job,d,j['amp'],j['gamma'],*[r[7]for r in diag],flush=True)
 # t, position, width, peak, neutral, edge, joint phase, joint amplitude
 return [job,diag,[[row[k]for k in [0,14,4,9,10,11,12,13]]for row in traces]]
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/probe'
  subprocess.run(['c++','-O3','-std=c++17','-x','c++','-','-o',exe],input=source,text=True,check=True)
  with ThreadPoolExecutor(4)as pool:
   with open('data.jsonl','w')as f:
    for x in pool.map(run,cases()):f.write(json.dumps(x,separators=(',',':'))+'\n');f.flush()
