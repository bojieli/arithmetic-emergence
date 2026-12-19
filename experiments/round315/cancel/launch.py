from acquire import *
import time,datetime
deadline=int(datetime.datetime(2026,12,14,3,16,tzinfo=datetime.timezone.utc).timestamp())
for i,row in enumerate(Path('inputs.txt').read_text().splitlines()):
    if time.time()>=deadline:break
    f=Path(f'raw{i}.txt')
    if f.exists():continue
    for attempt in range(3):
        tmp=Path(f'raw{i}.try{attempt}')
        if tmp.exists():continue
        start=time.time();print('starting',i,attempt,time.asctime(time.gmtime()),flush=True)
        with tmp.open('x') as out:
            code=subprocess.run(cmd(),input=row+'\n',text=True,stdout=out).returncode
        if code==0:
            tmp.rename(f)
            print('finished',i,time.time()-start,flush=True);break
        if code!=255 or time.time()>=deadline:sys.exit(code)
