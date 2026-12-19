import numpy as np,sys
def run(name,dt):
 d=np.loadtxt(name,skiprows=1)
 print(name,'R, stride, exact defect, spatial piece, Bdt defect, endpoint, corrected R688 proxy, all ppm')
 for r in (80,120,160):
    for stride in [1,round(2/dt)]:
        t,_,E,S,D,H,P,Q,J,A,U,L,C,B,Z,D2,low=d[d[:,1]==r][::stride].T
        avg=lambda z:np.trapezoid(z,t)/(t[-1]-t[0])
        end=lambda z:(z[-1]-z[0])/(t[-1]-t[0])
        assert max(abs(D-D2))<1e-10
        m=avg(E)
        Bdt=dt*dt*L/8
        print(r,stride,*np.round(np.array([end(D+Z)-avg(C+B),avg(C-(E-S-H)),avg(B-Bdt),-end(Z),avg(S+H-E-Bdt)+end(D)])/m*1e6,9))
for name,dt in [('alg4.dat',.25),('alg2.dat',.25),('algt.dat',.125)]:run(name,dt)
