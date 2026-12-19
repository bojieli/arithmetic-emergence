import csv
import numpy as np
from pathlib import Path
J=[0,1,2,-2,-1]
def empirical(k):
    n={'mirror':540,'cut':540,'minus':544,'half':544,'ii':550,'i1':550}[k]
    path=Path(f'../../round{n}/compact')
    rr=list(csv.DictReader(open(path/'timing.csv')))
    y=np.array([float(r['calibrated']) for r in rr if r.get('name',r.get('label'))==k and int(r['R'])==88])
    assert len(y)==5
    s=[]
    for j in J:
        f=path/'data'/f'w_b_260_{j}_{k}_2_0.05_1100.npz'
        if not f.exists():break
        w=np.load(f)
        mode='fixed' if 'fixed_64_2' in w else 'boost'
        s.append((w[mode+'_64_2']/w[mode+'_64_0'])[:,:2])
    return np.stack(s,axis=-1),y
def projected(k):
    prefix={'mirror':'../../round540/tide/wide_140_','minus':'../../round544/tide/amp_-1.0_140_','cut':'../../round544/tide/amp_0.0_140_','ii':'../../round550/tide/common_','half':'../../round544/tide/amp_0.5_140_','i1':'../../round550/tide/mixed_','opposite':'../../round547/tide/opposite_','single':'../../round547/tide/single_','mix':'../../round547/tide/mix_'}.get(k,f'amp_{k}_140_')
    y=[];s=[]
    for j in range(5):
        w=np.load(prefix+str(j)+'.npz')
        z=w['s'][400:1081,:2]
        s.append(z[:,:,1 if z.shape[2]==5 else 2]/z[:,:,0])
        y.append(w['net'][1])
    return np.stack(s,axis=-1),np.array(y)
def harmonic(y):return np.fft.fft(y,axis=-1)[...,1]/5
def rms(y):return np.sqrt(np.mean(abs(y)**2))
def single_fit(z,d,i):
    arr=np.stack([d.ravel(),i.ravel()],axis=1)
    cols=np.vstack([arr.real,arr.imag])
    rhs=np.r_[z.real.ravel(),z.imag.ravel()]
    x=np.linalg.lstsq(cols,rhs,rcond=None)[0]
    return x[0]+1j*x[1]
class Calibration:
    def __init__(self,reader):
        self.z,self.c=reader('cut')
        m,ym=reader('minus')
        p,yp=reader('mirror')
        i,yi=reader('ii')
        self.template=(p-m)/2
        self.imag=i[:,:,0]-self.z[:,:,0]
        self.L=(yp-ym)/2
        self.q=((yp+ym)/2-self.c).mean()
        self.by=(yi-self.c).mean()-self.q
    def bias(self,a):
        return self.L.mean()*a.real+self.by*a.imag+self.q*abs(a)**2
    def est(self,s,y):
        answers={}
        if s.shape[-1]==5:
            d=harmonic(self.template)
            answers['shape']=np.conj(np.vdot(d,harmonic(s-self.z))/np.vdot(d,d))
        answers['timing']=np.conj(harmonic(y-self.c)/harmonic(self.L))
        answers['j0']=single_fit(s[:,:,0]-self.z[:,:,0],self.template[:,:,0],self.imag)
        return answers
    def display(self,s,y):
        for label,a in self.est(s,y).items():
            print(label,'a',a,'bias',self.bias(a),'mean',self.c.mean()+self.bias(a))
if __name__=='__main__':
    f=np.load('../compact/blind.npz')
    s,y=f['s'],f['y']
    assert s.shape==(681,2,5) and y.shape==(5,) and abs(y.mean())<1e-6
    for reader in [empirical,projected]:
        print(reader.__name__);Calibration(reader).display(s,y)
