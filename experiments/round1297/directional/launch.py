import subprocess,base64,concurrent.futures
data=base64.b64encode(subprocess.check_output(['tar','czf','-','jobs.py','protocol.md','start.sh','directional.cu','graph.h','analyze.py','estimator.py','freeze.sha256'])).decode()
def launch(item):
 host,offset,count=item
 cmd=f'mkdir /dev/shm/ae1297 && cd /dev/shm/ae1297 && echo {data} | base64 -d | tar xzf - && sha256sum -c freeze.sha256 && bash start.sh {offset} {count}'
 print(host,subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=120).decode())
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 list(pool.map(launch,[('cloudml',0,4),('cloudml2',4,8),('cloudml4',12,8),('cloudml5',20,4)]))
