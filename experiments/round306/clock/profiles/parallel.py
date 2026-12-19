from launch import *
from detached import launch_job
def after(gpu,pid):
    key={2:'B',3:'C'}[gpu]
    for line in (root/'plan.sha256').read_text().splitlines():
        sha,path=line.split()
        assert hashlib.sha256((root/path).read_bytes()).hexdigest()==sha
    if pid:
        while remain()>1200:
            try:os.kill(pid,0)
            except ProcessLookupError:break
            time.sleep(15)
    if remain()<1200:return
    for row in batches():
        n,c=row[gpu-2]
        assert (base/(n+'.bin')).exists(),n
    call=runner(gpu,base/'clock.cu')
    folder=root/key;folder.mkdir(exist_ok=True)
    for d,L in panels:
        cases=cases_for(key,d,L)
        for name,c in cases.items():
            if remain()<1200:return
            assert c['mean']==s.mean
            launch_job(gpu,call,name,c,folder)
if __name__=='__main__':after(int(sys.argv[1]),int(sys.argv[2]))
