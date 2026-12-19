from base import *
K=.5080384924246152
def score(tag,m):
 def load(g):
  stem=prefix(m,g)
  if tag=='weak':
   f=stem;old=Path('../../round'+('859' if m=='.48' else '861')+'/center')/f
   bank=open_bank('../../round'+('847/volume' if g=='0' else '855/motion')+'/'+stem+'.npy')
  else:
   f=tag+'/'+stem;old=Path('../../round867/profiles')/f
   bank=open_bank(str(old)+'.bank.npy')
  a=np.loadtxt(f+'.txt')
  assert np.max(abs(a-np.loadtxt(str(old)+'.txt')))<1e-7
  y=np.load(f+'.npy',mmap_mode='r')
  if tag=='weak':y=y[:,4]
  return a[:,1],np.load(str(old)+'.npy'),bank,y
 raw={g:load(g) for g in ['0']+sgn}
 if tag=='weak':rest=axis('0','0')
 else:
  a=np.loadtxt('../../round813/transfer/'+tag+'/balanced_0_.02_0_240.txt')
  rest=series(a[:,1],a[:,2:127])
 for R in [55,40,65]:
  for sub in [False,True]:
   data=[rest]
   for g,(x,e,bank,y) in raw.items():
    bg=.5*K*float(g)**2*2*np.pi*np.where(r==0,.25,r)[:,None]
    p,dx=track(e+(bg-K*float(g)*y) if sub else e,x,R)
    assert dx<.001
    data.append(series(p,vol.sample(bank,p)))
   for lo in [40,60,61]:
    q=metrics(*(regress(v,lo) for v in data))
    print(tag,m,R,sub,lo,*[f'{k}={q[k]:.8g}' for k in ['v','accErr','aPlainErr','rateErr','phaseErr','cCausalErr','valid','joint']],flush=True)
if __name__=='__main__':
 for m in ['.48','.40']:score('weak',m)
