import sys
sys.path.insert(0,'../../round571/sensitivity')
import numpy as np
alpha=.06283480315087643
def common(start,track):
 return next(float(s.split()[-1]) for s in open('../../round571/sensitivity/common.txt') if s.startswith(f'mixed {start} {track} '))*1e-6/.02
def change(c0,cc,v,start,track):
 r=np.sqrt((1-(v/cc)**2)/(1-v*v))
 k=(c0/cc-1)*v*v/(cc*cc-v*v)
 return np.log(r)+np.log1p(alpha*k)+(c0+cc-2)*common(start,track)/2
if __name__=='__main__':
 for start in (200,400):
  for track in ('peak','centroid'):
   for label,cs in [('R578',(.01,0)),('R581',(0,.01)),('R580',(.02,.02))]:
    x,y=cs
    v=.435
    pair=[change(1+s*x,1+s*y,v,start,track)*1e6 for s in (-1,1)]
    print(label,start,track,'added ppm %.6f illustrative v=.435 minus %.6f plus %.6f half %.6f'%(5e5*(x+y)*common(start,track),*pair,(pair[1]-pair[0])/2))
