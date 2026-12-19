from pathlib import Path
import numpy as np
import json,sys
def force(s,lin=False):
 a=s[:,:,0,:]
 w=s[:,:,2:,:].reshape(*a.shape[:2],3,9,2,5)
 t=np.tanh(a);L=np.tanh(4*t)
 C=np.exp(t+.5*t*t)
 V=lambda x:np.exp(.5*np.tanh(4*np.tanh(x)))
 g=V(a)
 coeff=np.array([73920,13860,0,-9240,-2464,0,2016,264,-231],float)/78125
 primitive=(6*a-np.einsum('itajrZ,j->itZ',w,coeff))/8
 base=primitive.copy();variable=np.zeros_like(base);B=np.zeros_like(base)
 for j in range(3):
    plus=w[:,:,j,2,0,:];minus=w[:,:,j,2,1,:]
    pp=w[:,:,j,5,0,:];mm=w[:,:,j,5,1,:]
    c=2*a-plus-minus;d=2*plus-a-pp;e=2*minus-a-mm
    row=.04*c+(2*c-d-e)/300
    base+=row
    vp=V(plus);vm=V(minus)
    variable+=.04*((a-minus)*vm+(a-plus)*g)+(2*g*c-vp*d-vm*e)/300-row
    B+=.04*(plus-a)**2+c*c/300
 if lin:return dict(linear=base,C=0*base,V=0*base,dV=0*base)
 return dict(linear=base,C=(C-1)*base,V=C*variable,dV=C*g*(1-L*L)*(1-t*t)*B)
def canonical(a):
 x=[.046910077030668,.230765344947158,.5,.769234655052842,.953089922969332]
 y=[.118463442528095,.239314335249683,.284444444444444,.239314335249683,.118463442528095]
 return a*sum(v*np.exp(-np.tanh(r*a)-.5*np.tanh(r*a)**2) for r,v in zip(x,y))
def mode(a):return np.fft.fft(a,axis=-1)[...,1]/5
def analyze(d):
 m=d['m'];dt=d['dt'];name=d['name'];lin=d['group']=='free'
 v=np.loadtxt(name+'.dat');h=v[:,1:65].T;g=v[:,65:].T
 t=v[:,0];W=h[59]/h[30];n=len(t)
 dtp=np.float64 if d['precision']=='double' else np.float32
 raw=np.fromfile(name+'.bin',dtype=dtp).reshape(n,4,56,5).astype(float)
 assert n==1+round(d['T']/dt)
 # Coordinates refer to W sites floor(W_t)−1 through floor(W_t)+2.
 def interp(x,R):
    z=R+1;idx=np.floor(z).astype(int);a=z-idx
    assert idx.min()>=0 and idx.max()<=2
    i=np.arange(len(x))
    return x[i,idx]*(1-a)+x[i,idx+1]*a
 def fixed(x):
    return (interp(x[:-1],W[:-1]-np.floor(W[:-1]))+interp(x[:-1],W[1:]-np.floor(W[:-1])))/2
 def later(x):
    return (interp(x[1:],W[:-1]-np.floor(W[1:]))+interp(x[1:],W[1:]-np.floor(W[1:])))/2
 A=raw[:,:,0];P=mode(raw[:,:,1])
 Z=m*mode(A if lin else canonical(A))+1j*P
 z=interp(Z,W-np.floor(W))
 chk=np.max(abs(z-g[8]-1j*g[9]))/np.max(abs(z))
 assert chk<1e-6,(name,chk)
 dz=np.diff(z);log=np.log(z[1:]/z[:-1]);J=log/dz
 mask=t>=d['T']/2
 def phase(x):return float(np.polyfit(t[mask],np.r_[0,-np.cumsum((J*x).imag)][mask],1)[0])
 def term(u):
    f=mode(u);a=fixed(f);b=later(f)
    return -dt*(m*dt*.5*a+.5j*(a+b))
 terms=force(raw,lin)
 inc={k:term(a) for k,a in terms.items()}
 inc['mP']=m*dt*fixed(P)
 inc['translation']=dz-(later(Z)-fixed(Z))
 err=dz-sum(inc.values());total=phase(dz)
 byterm={k:phase(a) for k,a in inc.items()};byterm['remainder']=phase(err)
 assert abs(sum(byterm.values())-total)<1e-9
 changed={}
 for variant in ['remove_second','remove_scalar','only_first']:
    spec=np.fft.fft(raw,axis=-1)
    if variant!='remove_scalar':spec[...,2:4]=0
    if variant!='remove_second':spec[...,0]=0
    alt=np.fft.ifft(spec,axis=-1).real
    change=term(sum(force(alt,lin).values())-sum(terms.values()))
    changed[variant]=phase(change)
 return dict(name=name,group=d['group'],R=d['R'],k=d['k'],frequency=total,terms=byterm,changes=changed,
          max_jump=float(np.max(abs(log.imag))),min_point=float(min(abs(z))/abs(z[0])),
          max_motion=float(np.max(abs(np.diff(W)))),check=float(chk),local_error=float(np.max(abs(err/z[:-1]))))
def summarize(rows):
 for x in rows:
    ref=next(r for r in rows if r['R']==x['R'] and r['group']==x['group'] and not r['k'])
    f=ref['frequency']
    x['differential']={k:(x['terms'][k]-v)/f for k,v in ref['terms'].items()}
    x['altered']={k:(x['changes'][k]-v)/f for k,v in ref['changes'].items()}
    x['shift']=x['frequency']/f-1
    x['lab']=x['shift']-x['differential']['translation']
    if x['k']:print(x['name'],*[f'{w:.6g}' for w in (x['shift'],x['lab'],x['differential']['translation'],x['differential']['remainder'],*x['altered'].values())])
 if rows:
    print('max',*[max(x[k] for x in rows) for k in ('max_jump','max_motion','check','local_error')],'min_point',min(x['min_point'] for x in rows))
if __name__=='__main__':
 partial='--partial' in sys.argv;rows=[]
 for d in json.load(open('plan.json')):
    if partial and not Path(d['name']+'.dat').exists():continue
    rows.append(analyze(d))
 summarize(rows)
 if not partial:json.dump(rows,open('results.json','w'),indent=1,allow_nan=False)
