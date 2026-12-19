from acquire import *
import time
for trial in range(2):
    if time.time()>=1797217740:break
    print('starting',trial,time.asctime(time.gmtime()),flush=True)
    f=Path('raw.try%d'%trial)
    if f.exists():continue
    with f.open('x') as out:
        code=subprocess.run(cmd(),input=Path('inputs.txt').read_text(),text=True,stdout=out).returncode
    if code==0:f.rename('raw.txt');break
    if code!=255:sys.exit(code)
