from run import *
from tempfile import TemporaryDirectory
def runlong(k):
 base=Path('../../round1242/binding')
 with TemporaryDirectory(dir='.') as tmp:
  root=Path(tmp)
  s=(base/'branch.cpp').read_text().replace('lround(.5/dt)','1').replace('%.2f,','%.4f,')
  path=root/'fine.cpp';path.write_text(s)
  exe=root/'fine'
  subprocess.run(['clang++','-std=c++17','-O3','-mcpu=native','-I',base,path,'-o',exe],check=True)
  a=profile(.5,3072,86,k)
  dat=root/'launch'
  np.savetxt(dat,a[:,[0,1,2,4,5]])
  cmd=[exe,'.5','4','3072','16','.08','1','1',dat]
  q=np.loadtxt(subprocess.check_output(cmd).splitlines(),delimiter=',',skiprows=1)
 out=[]
 for d in [1,4]:
  z=q[::d];dt=.125*d
  for off in [0,2]:
   y=z[:,5+off]-1j*z[:,6+off];v=z[:,14+off]-1j*z[:,15+off]
   for name,p in [('raw',y),('filter',(y+1j*v/(m0 if off==0 else m1))/2)]:
    r=-np.angle(p[1:]/p[:-1])/dt
    amp=abs(p/p[0])
    bad=np.where((amp[1:]<.05)|(r<=0)|(r*dt>=np.pi))[0]
    out.append(dict(k=k,dt=dt,mode=off//2,name=name,minamp=min(amp),minrate=min(r),maxrate=max(r),first=z[bad[0]+1,0] if len(bad) else -1,ret=min(z[:,3]/z[:,2]),all=min(z[:,4]/z[0,1])))
 print(k,flush=True)
 return out
with ThreadPoolExecutor(2) as pool: rows=sum(pool.map(runlong,['ground','gauss']),[])
save('cadence',rows)
