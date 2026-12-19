from pathlib import Path
exec(Path('pole.py').read_text().split('exec(s+')[0])
s=s.replace("   print('pole'", """   js=[0]+[k for j in range(1,N+1) for k in [j,-j]]
   f,XF=kernel(X)
   force=np.stack([XF[abs(k)] if k<=0 else np.conj(XF[k]) for k in js],axis=1)
   def at(q):return np.argmin(abs(r-q))
   R=abs(Z[at(160),5,0]/np.interp(5,r,Z[:,1,0]))
   amp=h*np.sum((Z*force*r[:,None,None]*weights)[r<=150])/5
   P=2*np.sum(flux*side)/5
   print('coupling',label,h,N,L,'rate',z.real,'freq',side[5],'phaseOut',np.angle(Z[at(160),5,0]/Z[at(160)+1,5,0])/h,'R_ratio',R,'ampV',abs(amp),'P',P,'conversion',P/(2*abs(amp)**2))
   print('pole'""")
# separate power estimator (positive physical flux of real ± conjugate sidebands)
exec(s+'''
 save=False
 off=-.0004
 z=newton(fun,.000001+1j*(2*w+off),x1=.0000015+1j*(2*w+off),tol=1e-11,maxiter=12)
 save=True;fun(z)
''')
if __name__=='__main__':
 for law,q in [('b',10.87868),('s',10.92607)]:
    for h,N,L in [(.5,4,360),(.5,5,500),(.25,4,800)]:
        solve_pole((law,h,N,L,q))
