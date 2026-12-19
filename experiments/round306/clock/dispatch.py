from shared import *
from datetime import datetime,timezone
def remain():
    return (datetime(2026,12,14,6,25,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()
def batches():
    rows=[]
    def pair(d,L,a,b):
        rows.append(tuple(panel(d,L,[(*t,.032) for t in (a,b)]).items()))
    pair(4,50,('rest',0),('boost',.35))
    for d,L in ((6,36),(8,26),(4,36),(6,26)):
        pair(d,L,('rest',0),('boost',.35))
        pair(d,L,('boost',.2),('shift',.35))
        pair(d,L,('shift',.2),('boost',.275))
        pair(d,L,('boost',-.2),('shift',.275))
        pair(d,L,('shift',-.2),('boost',.125))
        pair(d,L,('boost',.425),('shift',.125))
    for d0,L0,d1,L1 in ((6,36,8,26),(4,36,6,26)):
        rows.append(tuple(next(iter(panel(d,L,[('shift',.425,.032)]).items())) for d,L in ((d0,L0),(d1,L1))))
    return rows
def launch(gpu):
    assert gpu in (2,3)
    for line in (base/'plan.sha256').read_text().splitlines():
        key,p=line.split()
        assert hashlib.sha256((base/p).read_bytes()).hexdigest()==key
    done=['d4L50boostp200g32','d4L50shiftp350g32']
    while remain()>1200 and not all((prior/(n+'.bin')).exists()for n in done):
        time.sleep(3)
    assert all((prior/(n+'.bin')).exists()for n in done)
    run=runner(gpu,base/'clock.cu')
    for row in batches():
        name,c=row[gpu-2]
        if remain()<1200:break
        run(str(base/name),c)
if __name__=='__main__':launch(int(sys.argv[1]))
