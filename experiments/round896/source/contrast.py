from score import *
def residual(k,q,j):
 real=k=='uniform'
 folder='../../round791/uniform' if real else {'m':'../../round883/replay','l':'../../round883/replay','p':'.'}[q]
 a=read(folder,k,{'l':'ww','m':'mw','p':'pw'}[q] if real else q)
 r=read('../../round863/third' if q=='p' else '../../round860/memory','isolated',q,1080)
 return (CubicSpline(r[:,j,6],np.arange(1081),extrapolate=False)(a[:,j,6])-t)*1e6
for j in [1,0,2]:
 v=np.stack([residual('replay',q,j)-residual('uniform',q,j) for q in 'lmp'],1)
 print('R',[28,36,42][j])
 for i,b in [(380,480),(480,720),(540,720),(600,720)]:
  w,m,p=np.polyfit(t[i:b+1],v[i:b+1],1)[0]
  print(i,b,'W M P',w,m,p,'M-W P-W P-M',m-w,p-w,p-m)
