from pathlib import Path
import hashlib,json,subprocess,base64,sys,numpy as np
n=int(sys.argv[1]);assert n in (1808,1812)
folder='graph' if n==1808 else 'species'
base=Path('../../round1806/level') if n==1808 else Path('.')
tag='0.125_0.0625_0'
d=json.loads(Path(f'../../round{n}/{folder}/results/cloudml/{tag}.out').read_text())
b=subprocess.check_output(['mier-connect','ssh','cloudml','--',f'base64 -w0 /dev/shm/ae{n}/{tag}.raw'],timeout=90)
raw=base64.b64decode(max(b.splitlines(),key=len),validate=True)
assert hashlib.sha256(raw).hexdigest()==d['sha256']
x=np.frombuffer(raw,dtype='<f8')[:19201*78].reshape(19201,6,13)[::4]
y=np.stack([np.loadtxt(base/f'phase-{s}-.125-{e}.txt')[:,1:] for s in ['1.25','1.5'] for e in ['0','.02','-.02']],axis=1)
print('host cloudml',n,'raw sha256',d['sha256'],'trace maximum',np.max(abs(x-y)))
assert np.max(abs(x-y))<1e-6
errs=[]
for line in (base/'summary.txt').read_text().splitlines():
 r=line.split()
 if n==1808:r.insert(1,'0.5')
 if r[0]!='.125':continue
 idx=['0','.02','-.02'].index(r[2])
 g,=[g for g in d['rows'] if g['stride']==4 and g['site']==int(r[3]) and g['sign']==idx]
 assert (r[5]=='True')==g['passed']
 errs.extend([abs(g['rates']-float(r[8])),abs(g['pairs']-float(r[9]))])
print('rate maxima compared',len(errs),'maximum ppm difference',max(errs))
assert max(errs)<.01
