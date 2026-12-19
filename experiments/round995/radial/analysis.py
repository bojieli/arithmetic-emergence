from pathlib import Path
import numpy as np
from scipy.integrate import simpson
tags=['weak','mixed','pure']
cuts=[12,24,36,48,64,80,96,120,160,220,320,480,720,960,9999]
def load(tag,h=.5,d=.04,name='main',T=1600):
 p=np.load(f'{name}_{tag}_{h}_{d}.npz')
 z=p['z'][:round(T/.4)]/p['E']
 en=p['en']/p['E']
 J=simpson(np.concatenate([np.zeros_like(z[:1]),z]),dx=.4,axis=0)*1.e6
 return J,en
def table(j,en):
 print('radius, cumulative J dev, shell energy ppm 300/600/900/1200, radial current/energy at 600')
 for i,r in enumerate(cuts):
  print(r,np.round(j[:,:i+1,0].sum(1),3),np.round(1e6*en[np.arange(750,3001,750)-1,i,0],3),round(en[1499,i,1]/max(1e-16,en[1499,i,0]),4))
if __name__=='__main__':
 for tag in tags:
  for h,d,name in [(.5,.04,'main'),(.5,.02,'main'),(.5,.04,'trim'),(1.,.04,'main')]:
   try:j,en=load(tag,h,d,name)
   except FileNotFoundError:continue
   print(tag,h,d,name)
   table(j,en)
