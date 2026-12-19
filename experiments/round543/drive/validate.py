from pathlib import Path
from model import *
import csv
from scipy.interpolate import CubicSpline
parent='../../round519/quiet'
def phase(a):return np.unwrap(np.angle(a))
def peak(a):return max(abs(a))
def paths(i,v,key,design):
 w=freq[i];name=f'{w}_180_{v}_1_0.05_905_1350.npz'
 f='winner_' if design else parent+('/quad_' if v==.016 else '/speed/speed_')
 r=np.load(f'{parent}/rest_{w}_0_0_1_0.05_905_1350.npz')
 d=np.load(f+name)
 assert all(np.isfinite(d[k]).all() for k in d.files)
 t=d['t'];assert np.array_equal(t,np.arange(2701)/2)
 x=d[key]
 u,a=(savgol_filter(x,41,3,deriv=j,delta=.5) for j in [1,2])
 g=phase(r['Worigin'])
 tau=cumulative_trapezoid(np.sqrt(1-u*u),t,initial=0)
 p=g-CubicSpline(t,g)(tau)
 lag=g-phase(d['Worigin'])
 moving=p+phase(d['W'+key])-g
 assert peak(np.diff(phase(d['W'+key])))<.5
 b=width[i]
 q=dict(profile='ABCD'[i],v=v,key=key,design=design,lag=lag[-1],path=p[-1],endpoint=1-lag[-1]/p[-1],mean=np.mean(1-lag[-121:]/p[-121:]),maximum=peak(moving)/p[-1],offset=peak(x[-121:])/b,residual=peak(u[-121:]),sep=peak(x)/b,speed=peak(u),accel=peak(a),amplitude=min(abs(d['Worigin'][-121:]/r['Worigin'][0])))
 return q,moving/p[-1]
def save(name,rows):
 with open(name,'w') as fp:
    wr=csv.DictWriter(fp,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
def main():
 rows=[];ext=[]
 for i,w in enumerate(freq):
    xp,up,p,e,m=model(f'raw/{i}_selected_1.npz')
    for key in ('e150','e100','track'):
        histories={}
        for v in (.016,.008):
            for design in (0,1):
                try:r,M=paths(i,v,key,design)
                except FileNotFoundError:continue
                histories[v,design]=M
                if not design:base=r
                r.update({k+'Ratio':r[k]/base[k] for k in ('path','sep','speed','accel')})
                r['pass']=max(abs(r[k]) for k in ('endpoint','mean','maximum'))<.1 and r['offset']<.01 and r['residual']<.001 and r['sep']>.2 and r['amplitude']>.8 and abs(r['speed']-v)<.001
                if design:
                    r['forecastRMS']=np.sqrt(np.mean((M-m*(v/.016)**2/r['path'])**2))
                    r['forecastL']=(p[-1]-e[-1])*(v/.016)**2
                else:r['forecastRMS']=r['forecastL']=None
                rows.append(r)
                if design and (key=='e150' or not r['pass']):
                    print('ABCD'[i],key,v,*[f'{r[k]:.6g}' for k in ['lag','path','endpoint','mean','maximum','offset','residual','speed','accel','pathRatio','sepRatio','speedRatio','accelRatio','forecastRMS']],r['pass'])
        if len(histories)==4:
            old,new=[(4*histories[.008,k]-histories[.016,k])/3 for k in [0,1]]
            q=dict(profile='ABCD'[i],key=key,baseline=peak(old),winner=peak(new),gain=1-peak(new)/peak(old),forecast=peak(m)/p[-1],forecastRMS=np.sqrt(np.mean((new-m/p[-1])**2)),baseRMS=np.sqrt(np.mean(old**2)),newRMS=np.sqrt(np.mean(new**2)))
            ext.append(q)
 save('data.csv',rows)
 if ext:save('extrapolation.csv',ext)
if __name__=='__main__':main()
