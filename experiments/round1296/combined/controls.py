"""Copy only reference samples at the same clock and energy cadences."""
import subprocess,base64,io,tarfile,os,concurrent.futures
from pathlib import Path
def sync(host):
 out=Path('controls')/host
 out.mkdir(parents=True,exist_ok=True)
 needs=[int(f.stem.split('_')[-1]) for f in (Path('results')/host).glob('4_1_0.0625_0_0_*.out') if not (out/(f.stem.split('_')[-1]+'.bin')).exists()]
 if not needs:return
 code="""import numpy as np, pathlib,io,tarfile,base64
buf=io.BytesIO()
with tarfile.open(mode='w:gz',fileobj=buf) as tar:
 for seed in """+repr(needs)+""":
  f=pathlib.Path('/dev/shm/ae1292')/f'1.25_1_0.0625_0_1_{seed}.raw'
  if not f.exists():continue
  a=np.memmap(f,dtype='<f8',mode='r',shape=(2401,5,384))[:,3,:9]
  data=a.tobytes()
  entry=tarfile.TarInfo(str(seed)+'.bin');entry.size=len(data)
  tar.addfile(entry,io.BytesIO(data))
print(base64.b64encode(buf.getvalue()).decode())"""
 cmd='echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | python3'
 raw=subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=90)
 with tarfile.open(fileobj=io.BytesIO(base64.b64decode(max(raw.splitlines(),key=len),validate=True))) as tar:
  for f in tar:
   assert f.isfile() and f.name in {str(x)+'.bin' for x in needs} and f.size==2401*9*8
   p=out/f.name
   tmp=out/(f.name+str(os.getpid())+'.tmp');tmp.write_bytes(tar.extractfile(f).read());tmp.replace(p)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
