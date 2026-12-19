from latefit import *
key='../../round518/breath/r518_3/mixed_rest_{}_2100_2.0_0.1_70.trace.npz'
a,b=(np.load(key.format(e)) for e in [.005,-.005])
phase=a['phase']-b['phase']
d=np.arange(-50,51)
pilot=np.correlate(phase,d,'same')/(d@d)/np.mean(np.diff(a['phase']+b['phase']))*2/.01
for f in sorted(glob.glob('amp/mixed_1_0.05_*_0.005.npz')):
    a,b=[np.load(f[:-9]+e+'.npz') for e in ['0.005','-0.005']]
    y=rate((a['F']-b['F'])/.01/np.mean(a['F']+b['F'])*2)
    for lo,hi in [(200,400),(400,800),(800,1200),(1200,1600),(1600,2050),(200,2050)]:
        q=pilot[lo:hi]; p=y[lo:hi]
        print(f,lo,hi,'offset %.6g rms %.6g variation %.6g'%(np.mean(q-p),np.std(q-p),np.std(q)))
