from score import *
def maxage(case,sign):
 if case=='opposed':
  assert (1-amplitude)/2-amplitude/32*T*(.5+2**-.5)>0
  return terms(case,sign,t)[1]
 L=amplitude/32
 assert 4*T*(1+amplitude)*L-2*(1-amplitude)**2<0
 u=t.copy()
 for i in range(8):
  f,B,Q=terms(case,sign,u)
  fp=0.
  amp,edges=profiles[case][-2:]
  for edge,q in edges:
   a=-amplitude*sign*amp*q
   fp+=a*(S.deriv()(np.clip((u-edge+30)/60,0,1))-S.deriv()(np.clip((u-edge-90)/60,0,1)))/60
  first=(1+f)**2*(2*t-u)-(u+2*(B+Q))
  second=2*(1+f)*fp*(2*t-u)-2*(1+f)**2
  u-=first/second
 assert max(abs(first))<1e-10
 assert np.all((u>=0)&(u<=2*t))
 return np.sqrt((u+2*(B+Q))*(2*t-u))-t
def score(case):
 U=np.array([maxage(case,j) for j in [1,-1]])
 P=np.array([point(case,j)[1] for j in [1,-1]])
 print(case,'maximum minus geodesic peak in microtime, differences after 540 and after 541',*np.round([np.max(abs((U-P)[:,i:]))*1e6 for i in [0,540,541]],9))
 assert np.min(U-P)>-1e-9
 assert np.max(abs((U-P)[:,541:]))<1e-9
 rows=[]
 for label,tag in [('W','l'),('M','m')]:
  a=[read(case,j,tag) for j in [1,-1]]
  for k,ap in enumerate([28,36,42,'fixed']):
   A=np.array([z[1][k] if k!=3 else z[2] for z in a])
   for m in ['plus','minus','even']:
    diff=parity(A-U,m)*1e6
    rows.append(dict(case=case,receiver=label,aperture=ap,sign=m,mean=np.mean(diff[540:]),minimum=min(diff[540:]),maximum=max(diff[540:]),npositive=np.sum(diff[540:]>0),mean600=np.mean(diff[600:]),end=diff[-1]))
    if k==1: print(label,ap,m,'mean,min,max,number positive,final',*np.round([np.mean(diff[540:]),min(diff[540:]),max(diff[540:]),np.sum(diff[540:]>0),diff[-1]],3))
 return rows
if __name__=='__main__':
 rows=[]
 for case in profiles:
  try:rows+=score(case)
  except FileNotFoundError as e:print('pending',case,e)
 with open('bound.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
