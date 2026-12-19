from dispatch import *
from types import SimpleNamespace
def ssh(cmd,host='cloudml2',timeout=200):
    for tries in range(12):
        try:
            result=subprocess.run(['ssh','-T','-o','ConnectTimeout=8',host,'bash -s'],input=cmd.encode(),stdout=subprocess.PIPE,timeout=timeout)
            if result.returncode==0:return result.stdout
            if result.returncode!=255:raise RuntimeError(result.returncode)
        except subprocess.TimeoutExpired:pass
        time.sleep(6)
    raise RuntimeError('relay unavailable')
class Background:
    def __init__(self,host,gpu,name):
        self.host=host
        assert name.isalnum() and gpu in (2,3)
        self.dir=('/tmp/arith306/clock/'if host=='cloudml2'else '/tmp/')+'det'+str(gpu)+name
    def run(self,args,input,stdout,check):
        assert args[2]==self.host
        src=input.decode()
        src=src[:src.index('d=$(mktemp')]+src[src.index('cat >sim.cu'):]
        src=src[:src.index('echo RECORDS')]
        s=self.dir
        launch=f'''set -eu
mkdir -p {s}
cd {s}
if test -f pid; then cat pid; exit; fi
cat >job.sh <<'ENDJOB'
trap 'echo $? >state' EXIT
'''+src+'''
ENDJOB
nohup setsid bash job.sh </dev/null >log 2>&1 &
echo $! >pid
cat pid
'''
        print('detached',s,ssh(launch,self.host).decode().strip(),flush=True)
        while True:
            status=ssh(f'cd {s} && if test -f state; then cat state; else echo working; fi\n',self.host).decode().strip()
            if status=='0':break
            if status!='working':
                msg=ssh(f'cd {s}; tail -6 log\n',self.host)
                raise RuntimeError((s,status,msg))
            time.sleep(12)
        blob=ssh(f'cd {s} && echo RECORDS "$(wc -c <records.txt)" "$(wc -c <aperture.bin)" && cat records.txt aperture.bin\n',self.host)
        header,b=blob.split(b'\n',1);tag,n,m=header.split()
        assert tag==b'RECORDS' and int(n)+int(m)==len(b)
        stdout.write(blob)
    def clean(self):
        ssh(f'cd {self.dir} && test "$(cat state)" = 0 && rm -f aperture.bin records.txt job.sh sim sim.cu cell.txt log state pid && cd .. && rmdir {self.dir}\n',self.host)
def launch_job(gpu,caller,name,c,folder=base):
    if (folder/(name+'.bin')).exists():return
    handle=Background('cloudml2',gpu,folder.name+name)
    caller.__globals__['subprocess']=handle
    caller(str(folder/name),c)
    handle.clean()
if __name__=='__main__':
    gpu=int(sys.argv[1]);call=runner(gpu,base/'clock.cu')
    for row in batches():
        n,c=row[gpu-2]
        if n in ('d6L36boostp200g32','d6L36shiftp350g32'):continue
        if remain()<1200:break
        launch_job(gpu,call,n,c)
