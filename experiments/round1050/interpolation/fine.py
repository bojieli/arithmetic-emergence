from pathlib import Path
import sys,numpy as np,subprocess
q='p'
sys.argv=['',q,'loaded','.0625']
exec(Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0])
sys.path.insert(0,'../../round1031/tangent')
from calibrate import rest,ref,record
import fitrate
d=subprocess.check_output(['../../round1022/online/fine',str(L),str(h),str(dt),str(T+16)],input=idx.astype('i').tobytes()+f.tobytes())
Z=np.frombuffer(d,'d').reshape(-1,65)[:,cl]
print('isolation',Z.shape,abs(Z[::16]-rest(q)).max())
assert abs(Z[::16]-rest(q)).max()<1.e-12
p,F=ref(Z)
F[:,0]/=16
fitrate.ref=lambda a:(p,F)
src=Path('../../round1044/area/compare.py').read_text()
src=src[src.index('def errors'):].replace("['l','m','p','414']","['p']").replace("errors('.',","errors('../../round1044/area',").replace("print(q,w,'odd","print('rms',q,w,np.sqrt((rms(a)**2).sum(0)),np.sqrt((rms(b)**2).sum(0)))\n  print(q,w,'odd").replace('[720,1440]','[360,720,1440]')
exec(src)
