import sys,subprocess as sp,shlex,hashlib,datetime,time,json,os
from pathlib import Path
mode=sys.argv[1]
tag=sys.argv[2]
gpu,host,deadline={'R254':(2,'cloudml',(5,24)),'R310':(4,'cloudml2',(6,24)),'R308':(5,'cloudml2',(6,24)),'R312':(2,'cloudml',(5,24))}[mode]
cut=int(datetime.datetime(2026,12,14,*deadline,tzinfo=datetime.timezone.utc).timestamp())
base='/tmp/arith306/beam' if gpu!=2 else '/tmp'
arch='native' if gpu==2 else 'sm_90'
def ssh(command,data=None):
 return sp.run(['ssh','-o','ConnectTimeout=12',host,command],input=data,stdout=sp.PIPE,stderr=sp.DEVNULL,check=True,timeout=75).stdout
if mode=='R308':
 d,r=map(int,tag.split('-'));n=d*r*10
 labels=json.loads(Path('forecast.json').read_text())[tag.replace('-','/')]['selected']
 args=''.join(f'{k} {amp} {nl}\n' for amp,nl in ((.01,0),(.01,1),(-.01,1),(.1,1),(-.1,1)) for k in labels)
 more=''
else:
 options,args=sp.check_output(['python3','config.py',tag],text=True).splitlines()[:2]
 n,d,*extra=options.split()
 more='' if not extra else '-DGAMMA0='+extra[0]
 args+='\n'
raw=Path('model.cu').read_bytes();digest=hashlib.sha256(raw).hexdigest()
key=f'{mode}-{tag}'
dest=Path(tag+('.dat' if mode=='R308' else '.bin'))
track=Path(key+'.active')
if dest.exists():sys.exit(0)
if not track.exists():
 assert cut>time.time()+60
 tmp=ssh(f'cd {base};mktemp -d {base}/{key}-XXXXXX').decode().strip()
 assert tmp.startswith(base+'/'+key+'-')
 driver=f'''set -e
export CUDA_VISIBLE_DEVICES={gpu}
trap 'echo $? >status.part;mv status.part status' EXIT
/usr/local/cuda/bin/nvcc -DSIDE={n} -DREF={d} {more} -arch={arch} -O3 model.cu -o g
test $(awk '/MemAvailable/ {{print $2}}' /proc/meminfo) -gt {300000000 if mode=='R254' else 220000000 if mode=='R310' else 175000000 if mode=='R312' else 10000000}
timeout $(({cut}-$(date +%s))) ./g <args >result
'''
 cmd=f"set -eu;cd {tmp};cat >model.cu;test $(sha256sum model.cu|cut -d' ' -f1) = {digest};printf %s {shlex.quote(args)} >args;printf %s {shlex.quote(driver)} >run"
 ssh(cmd,raw)
 if len(sys.argv)>3:
  pid=int(sys.argv[3]);path=sys.argv[4]
  cmd=f'''set -eu;cd {tmp}
if [ -e /proc/{pid}/exe ];then
 test "$(readlink /proc/{pid}/exe)" = "{path}/g"
 test "$(sha256sum {path}/model.cu | cut -d' ' -f1)" = {digest}
 test "$(readlink /proc/{pid}/fd/1 | cut -d: -f1)" = pipe
 kill -TERM {pid}
 for i in $(seq 1 20);do [ ! -e /proc/{pid}/exe ] && break;sleep 1;done
fi'''
  ssh(cmd)
 old=Path('disconnect-0245')
 for ext in ('part','log'):
  f=Path(tag+'.'+ext)
  if f.exists():old.mkdir(exist_ok=True);f.rename(old/f.name)
 track.write_text(tmp)
 ssh(f'cd {tmp};nohup sh ./run </dev/null >start.log 2>log &')
else:tmp=track.read_text().strip()
assert tmp.startswith(base+'/'+key+'-')
print(key,tmp,flush=True)
while time.time()<cut+120:
 try:
  state=ssh(f"cd {tmp};if test -f status;then cat status;else echo running;fi;cat log")
  code,log=state.split(b'\n',1)
  Path(tag+'.log').write_bytes(log)
  if code==b'0':
   record=ssh(f'cd {tmp};cat result')
   assert record and hashlib.sha256(record).hexdigest()==ssh(f"cd {tmp};sha256sum result|cut -d' ' -f1").decode().strip()
   Path(tag+'.part').write_bytes(record);Path(tag+'.part').rename(dest)
   ssh(f'cd {tmp};rm -f model.cu run args g result status start.log log;cd /;rmdir {tmp}')
   track.unlink()
   print('complete',key,len(record),flush=True);sys.exit(0)
  if code!=b'running':print('failed',key,code,flush=True);sys.exit(1)
 except (sp.CalledProcessError,sp.TimeoutExpired):pass
 time.sleep(15)
sys.exit(1)
