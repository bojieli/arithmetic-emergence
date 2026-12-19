from calc import *
r=Path('../../round902/roundtrip')
for D in [200,240,300]:
 states=[]
 for tag in ['weak','mixed']:
  t,y,x,v,g=run(D,tag)
  n=np.arange(1073)
  path=f'uniform_{tag[0]}w{D}_.04_'
  a=np.loadtxt(r/(path+'1080_2.txt')).reshape(1081,2,3,10)[:1073,:,:,3].copy()
  a[:,1]=np.nan
  old=Path('../../round'+{200:'791/uniform',240:'811/distance',300:'836/forecast'}[D])
  u=np.loadtxt(old/(path+'720_2.txt')).reshape(721,2,3,10)
  if u[0,1,1,4]:a[:721,1]=u[:,1,:,3]
  a=(a-a[0])*np.array([1,-1])[None,:,None]/c
  states.append((a,cs(t,x)(n),cs(t,v)(n)))
  print('D tag',D,tag,'predicted receiver t1072/source t720',x[0,-1],x[1,int(720/.5)],'measured',a[-1,0,1],a[720,1,1])
 (a,x,v),(b,z,w)=states
 for name,u in [('late',np.arange(900,1073)),('emission',np.arange(900,1073)-round(D/c)),('source',np.arange(560,721))]:
  for j in [1,0,2]:
   measured=b[:,:,j]-a[:,:,j]
   print(D,name,j,'delta displacement predicted/measured, fitted delta velocity predicted/measured',(z-x)[:,u[-1]],measured[u[-1]],np.polyfit(u,(z-x)[:,u].T,1)[0],np.polyfit(u,measured[u],1)[0])
