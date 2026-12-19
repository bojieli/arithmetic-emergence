import csv,math
rows=list(csv.DictReader(open('scores.csv')))
for t in [200,400]:
 for track in ['peak','centroid']:
  def slopes(label):
   p=[x for x in rows if int(x['start'])==t and x['track']==track and x['label']==label]
   p.sort(key=lambda x:float(x['c0'])*float(x['cc']))
   def read(x):
    v,a,b=[float(x[key]) for key in ['v','c0','cc']]
    k=(a/b-1)*v*v/(b*b-v*v)
    y=math.log1p(float(x['paired'])*1e-6)-math.log1p(float(x['chargedOnly'])*1e-6)
    return k,y
   a,b=map(read,p)
   return (b[0]-a[0])/2,(b[1]-a[1])/2
  k,y=slopes('R557'); j,z=slopes('R567')
  a=(y-z)/(k-j);mu=(y-a*k)
  print(t,track,'neutral %.6f charged %.6f combined %.6f common ppm %.4f err%% %.3f'%(y/k,z/j,a,mu*1e6,(a/.06283480315087643-1)*100))
