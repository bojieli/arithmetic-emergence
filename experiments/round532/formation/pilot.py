from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,'../../round525/clock')
from assess import ticks
h=np.hanning(101)*np.cos(.405*(np.arange(101)*2-100))/25
def fields(y,j):
    t=y[:,0]
    x=np.convolve(y[:,j],h)[:len(t)]
    return ticks(t,x)
def rate(t):
    return np.polyfit(t-t[0],np.arange(len(t))*2*np.pi,1)[0]
def features(y,b):
    t=y[:,0]
    E,F,R=y[(t>=b-2000)&(t<b),5:8].mean(0)
    return np.array([E,F,R,E/R,F/R,E**2,F**2,E/F])
def pilot():
    for tag in ['stand','narrow','wide','rot','ell01','ell05','random101','random102','random103','low101','low102','low103','mix101','mix102','mix103']:
        y=np.load('../../round525/clock/data/'+tag+'.npz')['y']
        u,a=fields(y,1)
        bs=np.arange(12000,50000,4000)
        s=np.array([rate(u[(u>=b)&(u<b+2000)]) for b in bs])
        x=np.array([features(y,b) for b in bs])
        print(tag,*['%.6g'%a for a in [*np.median(x,0)[:5],np.median(s),np.std(s),*s[:2]]])
if __name__=='__main__':pilot()
