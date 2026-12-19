"""Post hoc carrier stability across start and end times. Windows are correlated."""
from convergence import *
def scan():
 for family in ('mixed','pure'):
  pairs=[(load_pair(family,h,'strong'),load_pair(family,h,'rest')) for h in folders]
  for track,ph in [('peak','phase'),('centroid','pc')]:
   for start in range(200,401,25):
    for end in range(1850,2051,25):
     q=np.arange(start,end+1)
     values=[]
     for motion,rest in pairs:
      pred=np.sqrt(1-slope(motion,track,q)**2)
      values.append(1e6*(slope(motion,ph,q)/slope(rest,ph,q)-pred).mean())
     a,b,c=values
     delta=b-a
     ratio=(c-b)/delta if delta else np.nan
     rich=c+(c-b)/(1.25**4-1)
     yield dict(family=family,track=track,start=start,end=end,coarse=a,middle=b,fine=c,ratio=ratio,rich=rich,resid=c-b-q4*delta)
if __name__=='__main__':
 out=list(scan())
 save('sweep.csv',out)
 for family in ('mixed','pure'):
  sub=[d for d in out if d['family']==family]
  for k in ('coarse','middle','fine','ratio','rich','resid'):
   print(family,k,*np.round(np.percentile([d[k] for d in sub],[0,50,100]),6))
