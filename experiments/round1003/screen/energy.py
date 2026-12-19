import numpy as np
import subprocess as sp,sys
q=np.load('../../round998/arithreturn/walk.npz')
M=(4*np.eye(125)-sum(np.eye(125)[i] for i in q['ids'][:,1:].T))/8
for root in ['../../round996/neutral/','']:
    for s in [1,-1]:
        p=sp.Popen([sys.executable,root+'setup.py','998','960',str(s),'1430'],stdout=sp.PIPE)
        n=int.from_bytes(p.stdout.read(4),'little')
        m=2*n+1
        assert np.array_equal(np.frombuffer(p.stdout.read(625*4),'i'),q['ids'].ravel())
        x,v,b=[np.frombuffer(p.stdout.read(125*m*8)).reshape(125,m) for _ in range(3)]
        h=.04
        v=v/.02
        g=(2*x+x*x)
        p0=(g*(M@g)).mean(0)/8
        e=.5*(v*v).mean(0)
        a=.5*(b[:,:-1]*(np.diff(x,axis=1)/h)**2).mean(0)
        u=(p0.sum()+e.sum()+a.sum())*h
        # nonlinear neutral forcing and quadrature
        F=np.mean(.5*x*(M@g),axis=0)
        print(root,s,'energies ×1e6: kinetic, axial, onsite, total, f integral',*(np.array([e.sum()*h,a.sum()*h,p0.sum()*h,u,F.sum()*h])*1e6))
        # charge residual relative to source divergence. Heterogeneity produces large first-step mismatches.
        acc=np.diff(b[:,:-1]*np.diff(x,axis=1),axis=1)/h**2-.5*((1+x)*(M@g))[:,1:-1]
        print('peak acceleration, rms charged, neutral rms',abs(acc).max(),np.linalg.norm(acc-acc.mean(0))/np.sqrt(acc.size),np.linalg.norm(acc.mean(0))/np.sqrt(m))
        assert p.wait()==0
