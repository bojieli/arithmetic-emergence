import numpy as np,glob
for f in sorted(glob.glob('*_.025.txt')):
 d=np.loadtxt(f,ndmin=2)
 if len(d)<201:continue
 t=d[:,0];E=d[:,5:8]*4*np.pi
 ref=np.median(E[(t>=30000)&(t<=40000)],axis=0)
 blocks=E[1:1+200*((len(t)-1)//200)].reshape(-1,200,3).mean(1)
 print(f,int(t[-1]),'reference',ref,'last',blocks[-1],'fraction',blocks[-1,1]/ref[1],'first block below 90%',next(iter(100000*(1+np.where(blocks[:,1]<.9*ref[1])[0])),None))
