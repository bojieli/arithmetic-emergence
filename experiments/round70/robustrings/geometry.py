"""Exploratory Doppler prediction at completed-power plateaus, no fitted signal parameters."""
from diagnostics import clock
from run import load
import json,math
from pathlib import Path
def predict(key,R):
    axis,a,b,mode=key
    r=R[-1]
    pilot,P=clock(r[58:360]);signal,S=clock(r[360:662])
    v=.35;c2=1.01 if mode//10000!=1 else 1+.04*(mode%10000)/4096
    e=[1/math.sqrt(3) if axis==3 else float(axis==j) for j in range(3)]
    shifts=[0,0,0];data=[]
    for op in range(12):
        k=op%4;j=(op//4+1+k%2)%3
        shifts[j]+=(a,b,-a,-b)[k]
        move=.2*sum(p*q for p,q in zip(shifts,e))
        expected=P['omega']*v*move/(c2-v*v)
        start=50+15*op
        for tick in range(start+10,start+15):
            if tick%2:continue
            t=tick//2;lag=signal[t]-pilot[t]
            data.append((tick/5,move,lag,expected,lag-expected))
    assert shifts==[0,0,0] and len(data)==30
    return data
def rms(L):return math.sqrt(sum(x*x for x in L)/len(L))
def analyze(D):
    groups={}
    for key,R in D.items():
        axis,a,b,m=key
        groups.setdefault((axis,m),[]).extend(predict(key,R))
    out=[]
    for (axis,m),rows in groups.items():
        raw=rms([r[2] for r in rows]);err=rms([r[4] for r in rows])
        out.append(dict(axis=axis,mode=m,plateaus=len(rows),lag_rms=raw,prediction_error=err,ratio=err/raw,
                        max_lag=max(abs(r[2]) for r in rows),max_residual=max(abs(r[4]) for r in rows)))
        print(axis,m,'%.6g %.6g %.4g'%(raw,err,err/raw))
    return out
if __name__=='__main__':
    Path('geometry.json').write_text(json.dumps(analyze(load('samples.txt')),indent=1)+'\n')
