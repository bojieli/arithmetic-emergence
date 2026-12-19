exec(open('radcheck.py').read().split('for f in sorted')[0])
for f in sorted(glob.glob('cut*_-1.npz')):
 d=np.load(f)
 q=d['Q']
 t=d['t']
 T,A,_=peaks(q,.2)
 h=np.hanning(len(t))*np.exp(-2j*np.pi*t/T)
 def a(x):return ((x-x.mean())@h)*4/len(t)
 print(f,'Q width',np.ptp(q),'peak',T,A,'Q1,Q2 amplitudes relative to total at peak')
 for i in [0,2,3]:
    z=np.load(f.replace('_-1','_'+str(i)))
    print(i,'relQ1',np.round(a(d['q1'][:,i])/a(q),3),'removed',peaks(z['Q'],.2),'modes',peaks(d['modes'][:,i],.2,'c'))
 print('relQ2',np.round(a(q-d['q1'].sum(axis=1))/a(q),3))
