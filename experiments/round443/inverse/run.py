import numpy as np
from world import instrument
from predict import hessian,components,classify,rms,propagate,second_order
import csv
rng=np.random.default_rng(443)
perm=rng.permutation(625)
cases=rng.permutation(['edge','plain','orig','rev'])
profiles=rng.normal(size=(3,625))
signs=rng.choice([-1.,1.],625)
Ms=[]
guesses=[]
for i,kind in enumerate(cases):
    probe=instrument(kind,perm=perm)
    M=hessian(probe,625)
    Ms.append(M)
    print('world',i,'components',components(M),'signed RMS',rms(probe(signs)))
    for v in profiles:
        label,e,p=classify(M,probe,v)
        print('guess',label,'errors',*e,'exponent',p)
        guesses.append(label)
print('truth',cases)
print('max twisted discrepancy',max(abs(a-b).max() for a,k in zip(Ms,cases) for b,l in zip(Ms,cases) if 'plain' not in (k,l)))
assert guesses==list(np.repeat(cases,3))

def readout(Y):
    return (Y[:,5:10]@np.exp(2j*np.pi*np.arange(5)/5)).mean()/5
with open('waves.csv','w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['kind','h','dt','phi','epsilon','predRe','predIm','evenRe','evenIm','absError','rawAbs'])
    for kind in cases:
        probe=instrument(kind,False)
        M=hessian(probe,25)
        for h,dt in [(.5,1/32),(.5,1/64),(.25,1/32),(.25,1/64),(.125,1/128)]:
            for phi in [.43,-.43]:
                r=np.arange(0,16,h)
                X=(1+.5*np.cos(2*np.pi*r[:,None]/16))*np.cos(4*np.pi*np.arange(25)/5+phi)
                prediction=readout(second_order(M,X,h,dt))
                for e in [1/16,1/32,1/64]:
                    Y,Z=[propagate(1+s*X,probe,h,dt)-1 for s in (e,-e)]
                    observed=readout((Y+Z)/2)
                    pred=e**2*prediction
                    out.writerow([kind,h,dt,phi,e,pred.real,pred.imag,observed.real,observed.imag,abs(pred-observed),abs(readout(Y))])
