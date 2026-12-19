import sys,time,os
from pathlib import Path
root=Path(__file__).resolve().parent
src=(root.parent/'launch.py').read_text().split('def queue(')[0]
src=src.replace('here=Path(__file__).resolve().parent','here=Path(__file__).resolve().parent.parent')
src=src.replace("here/'collision.cu'","root/'coast.cu'").replace('dest=here/', 'dest=root/').replace('(here/(label','(root/(label')
src=src.replace("label=mark(d,L,g,A,sgn)","label=f'd{d}L{L}g{round(g*1000)}a{abs(round(A*100))}'+('p'if A>=0 else 'n')+str(sgn)")
src=src.replace('collision346b','coast346')
exec(src)
def matrix(gpu):
    for d,L in ((2,40),(4,40),(2,60),(4,50),(6,36)):
        if gpu==2:
            for g in (0.,.032,.30):yield d,L,g,0.,1
        else:
            for a,typ in ((.5,1),(.5,2),(-.5,2)):yield d,L,0.,a,typ
        for a in (.5,.10,1.):
            for typ in (1,2):
                for g in (.032,.30):
                    yield d,L,g,a if gpu==2 else -a,typ
def run(gpu,pid):
    while datetime.now(timezone.utc)<datetime(2026,12,14,6,5,tzinfo=timezone.utc):
        try:os.kill(pid,0)
        except ProcessLookupError:break
        time.sleep(6)
    assert (here/('d4L50g300a100'+('p'if gpu==2 else 'n')+'.txt')).exists()
    for args in matrix(gpu):
        if datetime.now(timezone.utc)>=datetime(2026,12,14,6,5,tzinfo=timezone.utc):return
        experiment(gpu,*args)
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]))
