import queueit as q
from datetime import datetime,timezone
import sys
class FinalBackground(q.Background):
    def __init__(self,host,gpu,name):
        assert gpu in (0,1,2,3) and name.isalnum() and host=='cloudml2'
        self.host=host
        self.dir='/tmp/arith306/clock/det'+str(gpu)+name
q.experiment.__globals__['Background']=FinalBackground
extra=list(q.batches(2))[-6:]
assert all(t[:2]==(6,36)for t in extra)
if __name__=='__main__':
    gpu=int(sys.argv[1])
    for label in sys.argv[2:]:
        if datetime.now(timezone.utc)>=datetime(2026,12,14,6,5,tzinfo=timezone.utc):break
        if label=='prior':
            assert gpu==2
            vals=(4,50,.3,.05,1)
        else:vals=extra[int(label)]
        q.experiment(gpu,*vals)
