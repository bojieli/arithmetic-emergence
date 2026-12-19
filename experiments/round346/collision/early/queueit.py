import sys,time,os
from pathlib import Path
root=Path(__file__).resolve().parent
source=(root.parent/'coast/sweep.py').read_text().split('exec(src)')[0]
exec(source)
src=src.replace('coast.cu','early.cu').replace('coast346','early346').replace("assert int(m)==count*16*c['m']","assert int(m)==count*32*c['m']")
exec(src)
def batches(gpu):
    for d,L in ((2,40),(4,40),(2,60),(4,50),(6,36)):
        head=((0.,0.),(.30,0.))if gpu==2 else ((0.,.10),(.032,0.))
        for g,a in head:yield d,L,g,a,1
        for g,a in ((.30,.10),(.30,.20),(.032,.10),(.30,.05)):
            yield d,L,g,a if gpu==2 else -a,1
def run(gpu,pid):
    while datetime.now(timezone.utc)<datetime(2026,12,14,6,5,tzinfo=timezone.utc):
        try:os.kill(pid,0)
        except ProcessLookupError:break
        time.sleep(8)
    if datetime.now(timezone.utc)>=datetime(2026,12,14,6,5,tzinfo=timezone.utc):return
    assert (here/'coast'/('d6L36g300a100'+('p'if gpu==2 else 'n')+'2.txt')).exists()
    for args in batches(gpu):
        if datetime.now(timezone.utc)>=datetime(2026,12,14,6,5,tzinfo=timezone.utc):return
        experiment(gpu,*args)
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]))
