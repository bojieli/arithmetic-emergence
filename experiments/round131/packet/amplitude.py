from gpu import *
from datetime import datetime,timezone
def extended():
    return {name.replace('p2','p6'):dict(c,amp=.6) for name,c in jobs(2).items() if c['gamma']==.001}
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    subprocess.run(['shasum','-a','256','-c','amplitude.sha256'],check=True)
    cost=200
    limit=datetime(2026,12,13,22,45,tzinfo=timezone.utc)
    for key,c in extended().items():
        if Path(key+'.txt').exists():continue
        avail=(limit-datetime.now(timezone.utc)).total_seconds()
        if avail<cost+120:
            print('insufficient time',key,avail,cost);break
        t=time.monotonic();batch({key:c});cost=max(200,1.02*(time.monotonic()-t))
