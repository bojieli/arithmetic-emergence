"""Retrospective timing diagnostic on the exact transformed coordinates."""
from launch import *
from scipy.interpolate import PchipInterpolator
from numpy.polynomial import Polynomial as P
import csv
c=np.sqrt(.95)
def Ushift(t,x,r,sine):
    z=np.clip((c*t-x-96)/32,0,2)
    b=ratio(r,sine)-1
    if sine:
        f=z/2-np.sin(np.pi*z)/(2*np.pi)
        g=3*z/8-np.sin(np.pi*z)/(2*np.pi)+np.sin(2*np.pi*z)/(16*np.pi)
        return (2*b*f+b*b*g)*32/c
    S=P([0,0,0,10,-15,6])
    H=(2*b*S+(b*S)**2).integ()
    return np.where(z<1,H(z),2*H(1)-H(2-z))*32/c
def pull(q,j,r,sine):
    t=q[:,0];x=q[:,j]
    shift=Ushift(t,x,r,sine)/2
    T=t+shift;X=x/c-shift
    steps=np.sqrt(np.diff(T)**2-np.diff(X)**2)
    exact=np.r_[0,np.cumsum(steps)]
    rho=q[:,j+6]
    approx=np.r_[0,np.cumsum((rho[:-1]+rho[1:])*.5*np.sqrt(.25**2-(np.diff(x)/c)**2))]
    return T,X,exact,approx
for key in cases():
 h,a,r,sine=key
 if r==1 or a==1:continue
 q=np.load(name(key))['q'];s=np.load(name((h,a,1,0)))['q']
 for m,label in enumerate(['phase','lag','short','fixed']):
    j=1+11*m
    T,X,tau,approx=pull(q,j,r,sine)
    assert max(abs(T[800:]-q[800:,0]-32*area(r)/c))<1e-10
    P1=[]
    for k in (1,3):
        def ph(z):return np.unwrap(np.angle(z[:,j+k]-1j*z[:,j+k+1]))
        P1.append(PchipInterpolator(ph(s),s[:,0])(ph(q)))
    i,l=np.where(approx[None,:]-approx[:,None]>=32-1e-10)
    rate=lambda z:1e6*(z[l]-z[i])/(approx[l]-approx[i])
    geom=rate(T-tau)
    print(h,r,sine,label,*[round(y,7) for y in (max(abs(X)),X[960],T[960]-tau[960],max(abs(rate(tau-approx))),max(geom),max(abs(rate(P1[0]-T))),max(abs(rate(P1[1]-T))))])
d=list(csv.DictReader(open('scores.csv')))
for m in ('phase','lag','short','fixed'):
 for amp in ('0.0625','1'):
    for start in ('0','200'):
        sub=[r for r in d if r['tracker']==m and r['scale']==amp and r['start']==start]
        print(m,amp,start,*[round(max(abs(float(r[k])) for r in sub),6) for k in ('err1','err2','xerr','analytic1','analytic2','analyticPair','measured1','measured2','measuredPair','naive1','naive2','hi','clips')],*[round(min(float(r[k]) for r in sub),6) for k in ('amp','lo','ret','margin')])
