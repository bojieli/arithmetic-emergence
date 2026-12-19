import subprocess,base64,concurrent.futures
data=base64.b64encode(subprocess.check_output(['tar','czf','-','jobs.py','profile.txt','carriers.txt','params.txt','protocol.md','start.sh','equilibrium.cu','graph.h','analyze.py','estimator.py','measure.py','basis.txt','basis.py','score.py','freeze.sha256'])).decode()
def launch(item):
 host,offset,count=item
 def run(cmd):
  return subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=120).decode()
 run('mkdir /dev/shm/ae1495')
 for i in range(0,len(data),64000):
  run(f'echo {data[i:i+64000]} >>/dev/shm/ae1495/src.b64')
 print(host,run(f'cd /dev/shm/ae1495 && base64 -d src.b64 | tar xzf - && sha256sum -c freeze.sha256 && bash start.sh {offset} {count}'))
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 list(pool.map(launch,[('cloudml',0,4),('cloudml2',4,8),('cloudml4',12,8),('cloudml5',20,4)]))
