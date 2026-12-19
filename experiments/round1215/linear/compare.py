from score import *
old=Path('../../round1211/together')
def joint(r,q,j,d,kind,a,sign):
 h=2.**-j
 z,f=[np.loadtxt(old/f'data/{h}_{d}_{a}_{sign}_{k}.dat') for k in [0,kind]]
 def traces(ref,obs,orig):
  x=obs[:,6 if orig else 1]
  tau=np.r_[0,np.cumsum(.25*np.sqrt(1-(4*np.diff(x)/c)**2))]
  ages=[]
  for k in (1,2):
   def ph(z):
    off=7+4*(k-1)
    return phase(z[:,off]+1j*z[:,off+1]) if orig else phase(field(z,k))
   ages.append(PchipInterpolator(ph(ref),t[:len(ref)])(ph(obs)))
  return x,tau,ages
 X,T,A=traces(r,q,False);Y,S,C=traces(z,f,True)
 w=np.arange(512,833);i,k=np.where(T[w][None,:]-T[w][:,None]>=32);i=w[i];k=w[k]
 ie,ke=np.where(S[w][None,:]-S[w][:,None]>=32);ii=w[ie];kk=w[ke]
 I=(S[k]-S[i])>=32;i=i[I];k=k[I]
 def errors(tau,age):return [1e6*((r[k]-r[i])/(tau[k]-tau[i])-1) for r in age]
 e,h2=errors(T,A);d1,d2=errors(S,C)
 peak=lambda x:x[np.argmax(abs(x))]
 return dict(h=h,d=d,kind=kind,a=a,sign=sign,count=len(i),count_old=len(ii),count_new=len(I),linear_first=peak(e),linear_second=peak(h2),linear_gap=peak(h2-e),old_first=peak(d1),old_second=peak(d2),old_gap=peak(d2-d1),max_change1=max(abs(e-d1)),max_change2=max(abs(h2-d2)),max_change_gap=max(abs(h2-e-d2+d1)),path=max(abs(X[w]-Y[w])),whole_path=(S[832]-S[512])-(T[832]-T[512]))
if __name__=='__main__':
 rows=[];panel=[]
 for k in [1,2]:
  for j in [2,3]:
   r,q=observed(j,4,12,k)
   for a,s in [(1,1),(.25,1),(.0625,1),(1,-1)]:
    rows.append(joint(r,q,j,4,k,a,s))
  for j in [3,4]:
   for W in [6,8,12,16,24,36,48]:
    r,q=observed(j,4,W,k)
    for end in (208,360):
     panel.append(dict(h=2.**-j,kind=k,W=W,end=end,**measure(r,q,end)))
 save('comparison',rows);save('width',panel)
