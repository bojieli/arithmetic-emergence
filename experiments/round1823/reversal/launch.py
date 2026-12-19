import subprocess,base64,concurrent.futures
data=base64.b64encode(subprocess.check_output(['tar','czf','-','jobs.py','continuum.py','discrete.py','profile-1.25-0.125.txt','profile-1.25-0.25.txt','profile-1.5-0.125.txt','profile-1.5-0.25.txt','profile-1.25-0.0625.txt','profile-1.5-0.0625.txt','spectrum.txt','protocol.md','start.sh','coupling.cu','graph.h','analyze.py','score.py','spectrum.py','freeze.sha256'])).decode()
def launch(item):
 host,offset,count=item
 def run(cmd):
  return subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=120).decode()
 run('mkdir /dev/shm/ae1823')
 for i in range(0,len(data),32000):
  run(f'echo {data[i:i+32000]} >>/dev/shm/ae1823/src.b64')
 print(host,run(f'cd /dev/shm/ae1823 && base64 -d src.b64 | tar xzf - && sha256sum -c freeze.sha256 && bash start.sh {offset} {count}'))
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 list(pool.map(launch,[('cloudml',0,4),('cloudml2',4,8),('cloudml4',12,8),('cloudml5',20,4)]))
