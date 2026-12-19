from inspectwalk import *
import subprocess,sys
sys.path.insert(0,'../../round969/walk')
from init import profile
from pathlib import Path
def run(n,tag,dr):
 ids,h,d,D=launch(n,support=100)
 _,X=profile(tag);X=X.reshape(2,125,-1);X-=X.mean(axis=1,keepdims=True)
 q=subprocess.check_output(['./coord',str(len(d)),str(h),str(round(96/dr))],input=ids.astype('i').tobytes()+D.tobytes()+d.tobytes()+X.transpose(0,2,1).tobytes())
 z=np.frombuffer(q,'d')
 b=z[:125];x=z[125:].reshape(-1,143)
 np.savez(f'coord{n}_{tag}_{dr}.npz',b=b,x=x)
 assert np.max(abs(x[2,18:]-(b-D[len(d)//2])))<1e-7
if __name__=='__main__':
 n=int(sys.argv[1])
 for tag,dr in [('pure',2),('pure',1),('weak',2),('mixed',2)]:run(n,tag,dr)
