import json,tempfile,subprocess,math
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
data=Path('../encounter')
def primary():return [(d,q,a,b,spin,g,L,c,.25,0) for (d,q,a,b,spin,law,g,L,c),_ in json.loads((data/'results.json').read_text())]
def contrast():return [(d,q,a,b,spin,g,L,c,A,offset) for (d,q,a,b,spin,law,g,L,c,A,offset),_ in json.loads((data/'contrast.json').read_text())['cases']]
def extra():
 for d in [4,5,6,7,8,10,12,16]:
  yield d,1,-1,-1,1,.001,40,.15,.25,0
  for A in [.25,1.5]:
   yield d,1,2,2,1,.001,40,.15,A,0
def send(job):
 lines=subprocess.check_output([exe],text=True,input=' '.join(map(str,job))+' 0\n')
 arr=[list(map(float,v.split()))for v in lines.splitlines()]
 assert len(arr)==5 and arr[3][0]==32*job[0]
 print(job,arr[3][5:7],flush=True)
 return [job,arr]
if __name__=='__main__':
 jobs=list(dict.fromkeys(primary()+contrast()+list(extra())))
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/solve'
  subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=off','modes.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(4)as pool:
   out=list(pool.map(send,jobs))
 Path('modal.json').write_text(json.dumps(out,allow_nan=False))
