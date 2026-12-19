from transfer import *
@lru_cache(None)
def detector(D,pair,j):
 side=int(pair in ('pw','pm'))
 label=pair[::-1] if side else pair
 root=Path('../../round928/matrix') if 'p' in pair else Path('../../round902/roundtrip' if pair[1]=='w' else '../../round920/swap')
 z=np.loadtxt(root/f'uniform_{label}{D}_.04_1080_2.txt').reshape(1081,2,3,10)[:,side,j]
 assert z[0,4]>0
 raw=z[:,3]*(1-2*side)/c
 x,v,_=demod(raw,z[:,6])
 P,V=predict(D,pair)
 smooth=savgol_filter(raw,65,2)
 velocity=savgol_filter(raw,65,2,deriv=1)
 return np.stack([raw-P,x-P,smooth-P])[:,u],np.array([x[1072],P[1072],kin(v),kin(V),kin(velocity)])
for j in [1,0,2]:
 E=[];rms=lambda q:np.mean(q*q,axis=-1)**.5
 print('D pair j rms raw demod smooth, x1072 demod prediction, kinetic demod prediction smooth')
 for D,p in pairs():
  try:
   e,k=detector(D,p,j);f,l=detector(D,'w'+p[1],j)
  except FileNotFoundError:print('pending',D,p,j);continue
  q=e-f;b=k-l
  print(D,p,j,*np.round(np.r_[rms(q),b],7))
  E.append(np.r_[rms(q),b[0]-b[1],b[2]-b[3],b[4]-b[3]])
 if len(E)==10:
  m=rms(np.array(E).T)
  print('pooled RMS raw demod smooth x1072 kinetics-demod kinetics-smooth',m,'pass',m[1]<min(.005,m[0]/4),sum(abs(np.array(E)[:,3])<.01)>=8,m[4]<.2)
