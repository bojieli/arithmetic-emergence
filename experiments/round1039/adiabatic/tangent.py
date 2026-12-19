import sys,numpy as np,subprocess
from pathlib import Path
from scipy.integrate import cumulative_trapezoid as integ
rad=sys.argv[1]
q='414' if rad in ('96','200') else rad
delay=180 if rad in ('96','200') else 0
sys.argv=['',q,'loaded','.0625']
src=Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0]
if rad=='200':
 src=src.replace(".split('q=subprocess')",""".replace("(96-r*c)/16","(200-r*c)/32").split('q=subprocess')""").replace('r>=155','r>=300')
exec(src.replace("tag=dict(l='weak',m='mixed',p='pure')[q]","tag='../../round1034/new/new'+q"))
sys.path.insert(0,'../../round1027/rate')
from fitrate import record
t=np.arange((T+L+1)*16)/16
def pulse(start,w):
 x=np.clip((t-start)/w,0,1)*np.pi
 return np.stack([w/np.pi*(10*x-7.5*np.sin(2*x)+1.5*np.sin(4*x)-np.sin(6*x)/6)/32,np.sin(x)**6])
H,B=pulse(240+delay,760)-1.25*pulse(580+delay,280)
out=subprocess.check_output(['../../round999/common/forward',str(L),'1','.0625','2184','1','1'],input=idx.astype('i').tobytes()+f.tobytes()+B.tobytes()+H.tobytes())
z=np.frombuffer(out,'d').reshape(T+1,-1)
a,p,y=z[:,:-1].reshape(T+1,3,65)[:,:,cl].transpose(1,0,2)
b=z[:,-1]
p=p+b[:,None]
d=('../../round1036/extent/' if delay else '../../round1034/new/')+rad
iso=np.load(d+'iso.npz')['a'][:,cl]
assert abs(iso[:len(a)]-a).max()<1e-8
def obs(e):
 A,h,err=record(iso,a+e*p+e**2*y,e*b,np.arange(len(a)))
 return np.stack([h[:,2],err])
eps=.0031655
x=eps*.002
pred=(obs(x)-obs(-x))*eps/(2*x)
even=(obs(x)+obs(-x)-2*obs(0))*(eps/x)**2/2
np.savez('lin'+rad+'.npz',pred=pred,even=even)
