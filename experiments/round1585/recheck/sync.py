from pathlib import Path
import json,subprocess,base64,concurrent.futures
def sync(job):
 host,source,folder=job
 root=Path(f'../../round{source}/{folder}/results')/host
 dest=Path('results')/str(source)/host;dest.mkdir(exist_ok=True,parents=True)
 names=[f.name for f in root.glob('*.out') if not (dest/f.name).exists()]
 if not names:return
 code=f'source={source}\nnames={names!r}\n'+Path('remote.py').read_text()
 cmd=f'cd /dev/shm/ae{source} && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 result=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=900))
 for n in names:
  tmp=dest/(n+'.tmp');tmp.write_text(json.dumps(result[n]));tmp.replace(dest/n)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,[(h,n,f) for h in ['cloudml','cloudml2','cloudml4','cloudml5'] for n,f in [(1566,'unequal'),(1578,'interior')]]))
