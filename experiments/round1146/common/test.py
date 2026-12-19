from verify import *
def test(group):
 rv=group+':rest'
 reference=PchipInterpolator(*raw(rv),extrapolate=False)
 rows=[]
 for tag in sys.argv[2:]:
  p,t=get(group+':'+tag)
  for code in ['joint-f371','joint-s399','joint-f500','joint-s500','rest']:
   if code=='rest':
    y=reference(p);mask=np.ones(len(y),bool)
   else:
    d=np.load('tables/'+code+'.npz')
    mask=(p>=d['x'][0])&(p<=d['x'][-1])
    y=np.interp(p[mask],d['x'],d['y'])
   assert np.isfinite(y).all()
   ix=np.flatnonzero(mask)+2000
   w,i,j,v,n=table_score(y,t[mask])
   rows.append(dict(group=group,record=tag,code=code,covered=len(ix),first=ix[0],last=ix[-1],worst=w,signed=v,i=ix[i],j=ix[j],count=n))
   print(group,tag,code,len(ix),round(w,4),ix[i],ix[j])
 with open(group+'.csv','w') as g:
  x=csv.DictWriter(g,fieldnames=rows[0]);x.writeheader();x.writerows(rows)
if __name__=='__main__':test(sys.argv[1])
