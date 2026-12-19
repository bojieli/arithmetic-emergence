from gpu import *
from datetime import datetime,timezone
def large():
    src=jobs(2)
    return {name.replace('p2','p5'):dict(c,m=800,n=1600) for name,c in sorted(src.items()) if c['gamma']==.001}
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    subprocess.run(['shasum','-a','256','-c','volume.sha256'],check=True)
    cost=880
    limit=datetime(2026,12,13,22,45,tzinfo=timezone.utc)
    for key,c in large().items():
        if Path(key+'.txt').exists():continue
        avail=(limit-datetime.now(timezone.utc)).total_seconds()
        if avail<cost+120:
            print('insufficient time',key,avail,cost);break
        t=time.monotonic();batch({key:c});cost=max(860,1.02*(time.monotonic()-t))
