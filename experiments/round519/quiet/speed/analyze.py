from pathlib import Path
import numpy as np,csv
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
def phi(z):return np.unwrap(np.angle(z))
def vel(z):return savgol_filter(z,41,3,deriv=1,delta=.5)
def rms(z):return np.sqrt(np.mean(z*z))
def peak(z):return max(abs(z))
def integral(z,t):return cumulative_trapezoid(z,t,initial=0)
def test(w,v,key):
 d=np.load(('../quad' if v==.016 else 'speed')+f'_{w}_180_{v}_1_0.05_905_1350.npz')
 r=np.load(f'../rest_{w}_0_0_1_0.05_905_1350.npz')
 b=np.load(f'../fine/g_525d180_{w}_1_0.05_905_0.016_1350_0.npz')
 assert all(np.isfinite(d[k]).all() for k in d.files)
 t=d['t'];assert np.array_equal(t,np.arange(2701)/2)
 p0=phi(r['Worigin']);u=vel(d[key])
 tau=integral(np.sqrt(1-u*u),t)
 P=p0-CubicSpline(t,p0)(tau)
 L=p0-phi(d['Worigin'])
 M=P+phi(d['W'+key])-p0
 assert peak(np.diff(phi(d['W'+key])))<.5
 x=b['x'];X,Y=b['W'].T;U,V=b['R'].T
 p=integral(vel(x)**2/2,t)*np.gradient(phi(X),t)
 m=p+((Y+x*U+.5*x*x*V)/X).imag
 k=(v/.016)**2
 l=-(Y/X).imag
 wid=d['width'][0]
 q=dict(profile=label,w=w,v=v,path=key,P=P[-1],L=L[-1],delta=P[-1]-L[-1],endpoint=1-L[-1]/P[-1],mean=np.mean(1-L[-121:]/P[-121:]),moving=peak(M)/P[-1],absolute=peak(M),forecast=k*l[-1],forecastbias=(k*l[-1]-L[-1])/P[-1],forecastRMS=rms(k*m-M)/P[-1],displacement=peak(d[key][-121:])/wid,residual=peak(u[-121:]),maximum=peak(u),sep=peak(d[key])/wid,amp=min(abs(d['Worigin'][-121:]/r['Worigin'][0])))
 q['timing']=max(abs(q[f]) for f in ('endpoint','mean','moving'))<.1
 q['reunion']=q['displacement']<.01 and q['residual']<.001 and abs(q['maximum']-v)<.001 and q['sep']>.2 and q['amp']>.8
 return q,M/P[-1],m/p[-1]
def save(fn,rows):
 with open(fn,'w') as out:
    wr=csv.DictWriter(out,fieldnames=rows[0].keys())
    wr.writeheader();wr.writerows(rows)
rows=[];ex=[]
for label,w in zip('ABCD',[.394591845,.407,.38798,.3894]):
 for key in ['e150','e100','track']:
    states=[]
    for v in (.008,.016,.024,.032):
        try:q,M,m=test(w,v,key)
        except FileNotFoundError:continue
        rows.append(q)
        if v!=.024:states.append((q,M))
        if key=='e150' or not(q['timing'] and q['reunion']):
            print(label,key,v,*[f'{q[k]:.6g}' for k in ('P','L','delta','endpoint','mean','moving','absolute','forecastRMS','displacement','residual','maximum','sep','amp')],q['timing'],q['reunion'])
    if len(states)<3:continue
    (a,A),(b,B),(c,C)=states
    M0=(4*A-B)/3;M1=(4*B-C)/3
    ex.append(dict(profile=label,path=key,endpoint=(4*a['endpoint']-b['endpoint'])/3,higherendpoint=(4*b['endpoint']-c['endpoint'])/3,moving=peak(M0),highermoving=peak(M1),predmoving=peak(m),peakchange=peak(M0-M1),radialRMS=rms(M0-m),lowerrms=rms(A-B),higherrms=rms(B-C),powerlow=np.log2(b['absolute']/a['absolute']),powerhigh=np.log2(c['absolute']/b['absolute']),powerLaglow=np.log2(b['L']/a['L']),powerLaghigh=np.log2(c['L']/b['L'])))
save('data.csv',rows)
if ex:save('extrapolation.csv',ex)
