from pathlib import Path
import subprocess,base64,json,csv
src=Path('analyze.py').read_text().split('def run(name):')[0]+"""
path=Path('1.25_1_0.125_3_50_158.raw')
a=np.memmap(path,mode='r',dtype='<f8',shape=(60001,2,7))
assert hashlib.sha256(a).hexdigest()==json.loads(path.with_suffix('.out').read_text())['sha256']
print(json.dumps([measure(a),[analyze(a[:,i],a[:,i,0])['flag'] for i in range(2)]]))
"""
pairs,flags=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--','cd /dev/shm/ae1403 && echo '+base64.b64encode(src.encode()).decode()+'|base64 -d|OPENBLAS_NUM_THREADS=1 python3']))
refs={int(r['width']):r for r in csv.DictReader(open('../../round1505/transport/summary.csv')) if (float(r['beta']),float(r['h']),float(r['dt']))==(.5,1,.125)}
assert len(pairs)==len(refs)==80 and not any(flags)
checks=[];delta=[]
for w,a,b in pairs:
 assert len(a)==len(b)==6
 checks.extend(abs(x-float(refs[w][col])) for x,col in zip([a[0],b[0],a[1],b[1]],['old','new','charge','double']))
 delta.append(max(abs(t[0]-t[5]) for t in (a,b))/(a[0]+b[0]))
assert max(checks)<1e-8 and max(delta)<.01
print('R1403 radius 24 beta .50 h=1 dt=.125,',len(checks),'means, max absolute error',max(checks),'max relative source variation',max(delta),'balance flags',flags)
