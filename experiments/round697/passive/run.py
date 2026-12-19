import numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
def prep(tag,h):
 r=np.arange(round(1140/h)+1)*h
 if tag in 'AB':
    C=25
    d=np.load('../../round466/native/native_%s_4.npz'%({'A':.394591845,'B':.407}[tag]))
    j=np.arange(C);x,z=j//5,j%5
    ids=np.stack([j,(j+5)%25,(j+20)%25,5*x+(z+x)%5,5*x+(z-x)%5],1)
    k=np.minimum(np.rint(r/.25).astype(int),4000)
    u=(d['X'][k].reshape(-1,C)-1)*np.minimum(r[:,None],1000)
    v=d['P'][k].reshape(-1,C)*r[:,None]
 else:
    C=125
    with open('../../round686/charge/'+tag+'.bin','rb') as f:
        ids=np.fromfile(f,np.int32,5*C)
        a,b=np.fromfile(f).reshape(2,2,C)
    u,v=(a[:,None,:]*np.exp(-r[:,None]**2/9800)+b[:,None,:]*np.exp(-r[:,None]**2/288))*r[:,None]
 return C,ids.astype(np.int32).tobytes()+u.T.tobytes()+v.T.tobytes()
def calc(job):
 tag,h,dt,w=job
 C,raw=prep(tag,h)
 d=np.frombuffer(subprocess.check_output(['./test',str(h),str(dt),str(w),str(C)],input=raw)).reshape(-1,3,12)
 return d
if __name__=='__main__':
 jobs=[(tag,h,dt,w) for tag in ['A','B','sel','rnd'] for h,dt,w in [(2,.125,50),(1,.0625,50),(2,.0625,50),(2,.125,100),(2,.125,0),(1,.0625,-1)]]
 import sys
 if len(sys.argv)>1:jobs=jobs[::6]
 with ThreadPoolExecutor(4) as p:
    for job,d in zip(jobs,p.map(calc,jobs)):
      np.savez_compressed('_'.join(map(str,job))+'.npz',d=d)
      print(job,d[-1,1],flush=True)
