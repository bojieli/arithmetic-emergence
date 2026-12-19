from settings import *
import sys,datetime
def runner(src):
    scope=vars(launch).copy()
    scope['remote']=launch.remote.replace(Path('force.cu').read_text(),Path(src+'.cu').read_text())
    body=Path('launch.py').read_text().split('def run(c):')[1]
    if src!='force':body=body.replace("c['steps']//8+1","c['steps']+1")
    exec('def run(c):'+body,scope)
    return scope['run']
def main():
    verify()
    launchers={k:runner(k) for k in ('force','variation','overlap')}
    for i in json.loads(Path('schedule.json').read_text())['order']:
        c=settings()[i]
        jobs=[('force',d) for t in triplets(c) for d in t]+[('variation',dict(c,i=300+i,gamma=.001,j=c['strength']))]+[('overlap',dict(c,i=400+2*i+k,j=0,gamma=g)) for k,g in enumerate([.001,0.])]
        for src,d in jobs:
            if '--bounded' in sys.argv:
                if datetime.datetime.now(datetime.timezone.utc)>=datetime.datetime(2026,12,13,20,52,30,tzinfo=datetime.timezone.utc):return
            launchers[src](d)
            print(src,d['i'],flush=True)
if __name__=='__main__':main()
