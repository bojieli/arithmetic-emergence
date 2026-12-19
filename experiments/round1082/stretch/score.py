"""R1082 local scoring. The only remote calls are in snapshot.py."""
import csv,sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid as integral
from snapshot import local,verify
sys.path.insert(0,'../../round1081/limit')
from tight import trial
from compare import wave,record,c
sys.path.insert(0,'../../round1058/action')
from test import trend,extract,window
ROOT=Path('../../round1080/forecast')
EPS=.008
names=dict(l='weak',m='mixed',p='pure')
class Scaled:
    def __init__(self,s):
        self.s=s
        self.e=EPS
        self.d=120*s
        self.base=wave(947)
        self.knots=[(l*s,r*s,w) for l,r,w in self.base.knots]
        self.times=np.arange(960*s+1,dtype=float)
    def F(self,x):return self.base.F(x/self.s)
    def W(self,t,x=0):
        a,b=self.base.W(t/self.s,x/self.s)
        return self.s*a,self.s*b
    def gradient(self):
        g=0.
        for l,r,w in self.knots:
            z=np.clip((self.times-l)/self.d,0.,1.)
            g+=w*30*z*z*(1-z)**2/self.d
        return g
@lru_cache(None)
def archived(q,T):
    if T==1080:
        src='863/third' if q=='p' else '860/memory'
        law='isolated'
    else:
        src='945/impulse' if T==720 else '947/reunion'
        law='high'
    return verify(f'../../round{src}/{law}_{q}200_.04_{T}_2',T)
def projection(a,z):
    assert len(a)>len(z)+8
    y,H,_=record(a,z,np.zeros(len(z)),np.arange(len(z)))
    assert np.isfinite(H).all() and max(y)<len(a)-8 and np.min(np.diff(y+.046*H[:,2]))>0
    return np.c_[y-np.arange(len(y)),H[:,2]]*1e6
@lru_cache(None)
def calibrated(q,j):
    a,_=archived(q,1080)
    M=[];Y=[]
    for T in [720,960]:
        z,_=archived(q,T)
        Y.append(projection(a,z)[window(T)].mean(0)@[1,.046]/64)
        M.append(extract(q,T,.008,j,dt=None)[3:5])
    return np.linalg.solve(M,Y)
def split(w,Y):
    t=w.times;s=w.s
    m=450*s;start=880*s
    D=(np.mean(w.W(m))-m)*1e6
    assert abs(D*2-(np.mean(w.W(t[-1]))-t[-1])*1e6)<1.e-5
    first=Y[m]-[D,0];second=Y[start:]-Y[m]-[D,0]
    f=np.array([1.,.046])
    fixed=Y@f
    # R1081 late clearance by outer bound, independently of observed velocities.
    outer=(1+EPS)*np.sqrt(t[start:]**2-(t[start:]-720*s)**2)-t[start:]
    margin=min((Y[start:,0]-abs(Y[start:,1]))*1e-6-outer)
    assert margin>0
    A=np.vstack([first,second])
    lp=linprog([0,1],A_ub=np.c_[A[:,1],-np.ones(len(A))],b_ub=-A[:,0],bounds=[(-1.,1.),(0,None)])
    assert lp.success
    late=fixed[start:]
    return dict(cap=2*D,full=late.mean()-2*D,first=first@f,second=second.mean(0)@f,
        firstraw=first[0],firstH=first[1],secondraw=second[:,0].mean(),secondH=second[:,1].mean(),
        peakSecond=max(second@f),postRise=max(late-np.minimum.accumulate(late)),
        clearanceMargin=margin,minimaxHalf=lp.fun,minimaxC=lp.x[0] if lp.fun>1.e-6 else '')
def path(w,x,Y):
    a,r=trial(w,x,12)
    assert r.sum()*1e6<.001
    tight=np.r_[0.,np.cumsum(a-1+r)]*1e6
    mid=450*w.s;start=880*w.s
    d=Y@[1,.046]-tight
    return dict(pathUpper=tight[start:].mean(),pathFirst=tight[mid],pathSecond=tight[start:].mean()-tight[mid],
        pathSup=max(0,max(d),.5*max(d-np.minimum.accumulate(d))),pathBracket=r.sum()*1e6)
@lru_cache(None)
def forecast(q,s):
    z=np.load(ROOT/f'{names[q]}_{120*s}_{s}.npz')
    u=z['z'];cap=float(z['bound'])
    m=450*s;end=880*s
    v=u[end:].mean(0);fixed=v[0]+.046*v[1]
    first=u[m,0]+.046*u[m,1]-cap/2
    return dict(xmid=u[m,5],xend=u[-1,5],raw=v[0],fixed=fixed,overlap=v[2],unit=v[3],
        cost=v[4],loss=cap-v[3],first=first,second=fixed-first-cap,full=fixed-cap,cap=cap)
def evaluate(q,s,dt,rest,drive):
    a,d=rest;z,r=drive
    w=Scaled(s);t=w.times;m=450*s;I=slice(880*s,None)
    assert len(t)==len(z)
    Y=projection(a,z)
    half=split(w,Y)
    raw,H=Y[I].mean(0)
    fixed=raw+.046*H
    pred=forecast(q,s)
    assert abs(pred['cap']-half['cap'])<1.e-5
    for j in [1,0,2]:
        x=trend(r[:,j,3]/c,r[:,j,6])
        overlap=(CubicSpline(d[:,j,6],np.arange(len(d)),extrapolate=False)(r[:,j,6])-t)*1e6
        assert np.isfinite(overlap).all()
        b=EPS/2*(w.F(t-x)-w.F(t+x))
        qk=calibrated(q,j)
        for span in ([45,21,65] if j==1 else [45]):
            v=savgol_filter(x,span,4,deriv=1)
            assert np.max(abs(v))<.1
            B,K=integral(np.c_[-EPS*w.gradient()*x,-.5*v*v],axis=0,initial=0)[I].mean(0)*1e6
            unit=B+K;joint=qk@[B,K]
            exact=integral((1+b)*np.sqrt(1-v*v)-1,initial=0)[I].mean()*1e6
            cost=integral(.5*(v-EPS*w.F(t))**2,initial=0)[I].mean()*1e6
            row=dict(q=q,scale=s,dt=dt,R=[28,36,42][j],span=span,raw=raw,H=H,fixed=fixed,overlap=overlap[I].mean(),
                xmid=x[m],xend=x[-1],velocity=max(abs(v)),cost=cost,loss=half['cap']-unit,B=B,K=K,
                unit=unit,joint=joint,exact=exact,qFit=qk[0],kFit=qk[1],unitPct=100*(fixed/unit-1),
                jointPct=100*(fixed/joint-1),exactPct=100*(fixed/exact-1),**half)
            if j==1 and span==45:row.update(path(w,x,Y))
            row.update({'pred_'+k:v for k,v in pred.items()})
            row.update({'err_'+k:row[k]-v for k,v in pred.items()})
            yield row
def validate(rows):
    # Cross-check the pre-existing independent R1079 and R1081 controls.
    ref=Path('../../round1079/scan/main.csv')
    with ref.open() as f:
        known={r['q']:r for r in csv.DictReader(f) if r['d']=='120' and float(r['dt'])==.02}
    # Fixed explicit baseline controls also catch accidental calibration/scale drift.
    frozen=dict(l=[10746.37594,-127.88076,10730.34538],m=[10860.95472,58.22278,10878.26908],p=[10855.96220,-23.19723,10881.16188])
    for row in rows:
        q=row['q']
        for k in ('raw','fixed','unit','joint','exact','first','second','cap','overlap'):
            assert abs(float(known[q][k])-row[k])<1.e-5,(q,k)
        assert max(abs(np.array([row[k]for k in ('fixed','second','unit')])-frozen[q]))<.0001
        assert abs(row['joint']-row['fixed'])<1.e-6
        assert abs(row["pathUpper"]-dict(l=10727.62621,m=10874.18836,p=10876.72190)[q])<1.e-4
    print('R947 replay validated against R1079 rows, frozen means, R1065 calibration and R1081 path control.')
def gate(table):
    m=table.get(('m','.02'));p=table.get(('p','.02'));half=table.get(('m','.01'))
    if m is not None and p is not None:
        passed=all(r['full']>100 and r['second']>200 for r in [m,p])
        print('M/P coarse protocol thresholds',passed)
    if m is not None and half is not None:
        dif={k:half[k]-m[k] for k in ['fixed','first','second','full','unit','joint','cost','pathUpper']}
        print('M dt .01 minus .02', {k:round(v,5)for k,v in dif.items()})
        stable=max(abs(dif['second']),abs(dif['full']))<30
        print('M full and second drift under 30',stable)
    if None not in (m,p,half):return 'PASS' if passed and stable else 'FAIL'
    return 'PENDING'
def main():
    allrows=[]
    for q in 'lmp':allrows.extend(evaluate(q,1,'.02',archived(q,1080),archived(q,960)))
    mainrows=lambda:[r for r in allrows if r['R']==36 and r['span']==45]
    validate(mainrows())
    for q,dt in [('l','.02'),('m','.02'),('p','.02'),('m','.01')]:
        a,b=[local(q,dt,law) for law in ['rest','high']]
        if a is None or b is None:
            print('pending',q,dt,'rest available',a is not None,'drive available',b is not None)
            continue
        allrows.extend(evaluate(q,2,dt,verify(a,1940),verify(b,1920)))
    rows=mainrows()
    for fn,table in [('all.csv',allrows),('main.csv',rows)]:
        with open(fn,'w') as f:
            p=csv.DictWriter(f,fieldnames=list(allrows[0]));p.writeheader();p.writerows(table)
    print('profile scale dt projected fixed full first second peakSecond unit joint exact exact% tightUpper supBound loss cost Δfull Δsecond vs forecast')
    for r in rows:
        print(r['q'],r['scale'],r['dt'],*(f'{r[k]:.5f}'for k in 'raw fixed full first second peakSecond unit joint exact exactPct pathUpper pathSup loss cost err_full err_second'.split()))
    base={r['q']:r for r in rows if r['scale']==1}
    table={(r['q'],r['dt']):r for r in rows if r['scale']==2}
    for k,r in table.items():
        a=base[k[0]]
        print('fractional velocity-cost improvement vs R947 .02',k,round(2*a['cost']/r['cost'],6),
            'R1080 forecast',round(2*a['pred_cost']/r['pred_cost'],6))
    print('R1082 protocol',gate(table))
if __name__=='__main__':main()
