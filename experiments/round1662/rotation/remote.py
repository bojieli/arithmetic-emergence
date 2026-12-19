maps={'core': [999874.4141246886, 163.34188792471485, -10.153952073825344, 37.76473616967057, -18.284531887044984, 999732.823969675, -176.85686003234466, 143.22565574202295, 22.296477246867795, -3.319592918518478], 'sensor': [999918.8734669365, 152.84942740726208, -32.58265131240153, 82.45217597138348, -31.66812892176802, 999778.0940045485, -167.0883216311845, 111.53467658458439, 56.599879965368345, -16.715286065605046]}
periods={'core': [1083, 840], 'sensor': [1083, 1083]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 data=json.loads(Path(name).read_text());out=[]
 for i,row in enumerate(data['rows']):
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
  for site,x,w,start in [('core',q,-1j*v/mass,0),('sensor',r[8:-8],-1j*velocity(r)/mass,4)]:
   for k in (0,1):
    p=(x+w)[:,k];m=(x-w)[:,k]
    def sm(z):return np.convolve(abs(z)**2,np.ones(97)/97,'valid')
    P,M=sm(p),sm(m)
    def first(cond,offset=48):
     ix=np.flatnonzero(cond)
     return None if not len(ix) else float(ix[0]*.5+offset+start)
    loss=first(abs(p)<.05*abs(p[0]),0)
    j=int(2*((loss or (19200-start))-start)-96)
    norm=P[0]
    out.append(dict(site=site,eps=row['eps'],k=k,loss=loss,firstReverse=first(M>P),firstHalf=first(M>.25*norm),counter=np.sqrt(M[j]/norm),positive=np.sqrt(P[j]/norm),minSum=((P+M)/norm).min(),maxCounter=np.sqrt(M.max()/norm),finalSigned=(P[-1]-M[-1])/norm))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
