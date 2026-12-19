import numpy as np
from pathlib import Path
def load(a,cut=140,mode='all'):
    if mode!='all':
        src=f'diag_{a:.1f}_{mode}_'
    elif a==1:
        src=f'../../round540/tide/{"full" if cut==102 else "wide"}_{cut}_'
    elif a==0 and cut==102:
        src='../../round540/tide/taper_102_'
    else:
        src=f'amp_{a:.1f}_{cut}_'
    y=[];s=[]
    for j in range(5):
        k=0 if mode in ['zero','neutral'] else j
        data=np.load(src+str(k)+'.npz')
        y.append(data['net'][1]);p=data['s'][400:1081]
        s.append(p[:,:,1]/p[:,:,0])
    return np.array(y),np.array(s)
def rms(y):return np.sqrt(np.mean(abs(y)**2))
def harmonics(y):return np.fft.fft(y,axis=0)/5
for cut in [102,140]:
    print('cut',cut)
    plus=load(1,cut);minus=load(-1,cut);zero=load(0,cut);half=load(.5,cut)
    for k in [0,1]:
        c=zero[k];l=(plus[k]-minus[k])/2;q=(plus[k]+minus[k])/2-c;err=half[k]-c-.5*l-.25*q
        print('target',k)
        for name,val in [('constant',c),('linear',l),('quadratic',q),('half_error',err)]:
            print(name,'mean SD',val.mean(),val.std(),'harmonic RMS',*[rms(z) for z in harmonics(val)])
for a in [-1,1]:
    y,s=load(a)
    for mode in ['all','neutral','zero','one','two']:
        val,shape=load(a,mode=mode)
        print('a mode',a,mode,'mean sd',val.mean(),val.std(),'RMS err, shape relative',rms(val-y),rms(shape-s)/rms(s),'shift harmonics RMS',*[rms(z) for z in harmonics(shape)])
