from freeze import *
import csv,glob,pathlib
def traces(folder,profile):
 paths=[glob.glob(f'{folder}/{profile}_{mode}_*2100_1.5_0.05_70*.npz') for mode in ('rest','kick')]
 if not all(paths):return
 return [dict(np.load(p[0])) for p in paths]
def measure(d,start,track):
 t=np.arange(start,2051)
 k='phase' if track=='peak' else 'pc'
 slope=lambda a,y:np.polyfit(t,a[y][t],1)[0]
 v=slope(d[1],track)
 r=slope(d[1],k)/slope(d[0],k)
 return v,r/np.sqrt(1-v*v)
def compare(label,folder,profile,c0,cc):
 unit=traces('../../round557/local/1.00',profile) or traces('../../round518/breath/r503_4',profile)
 data=traces(folder,profile)
 if data is None:return []
 rows=[]
 for t in (200,400):
  for track in ('peak','centroid'):
   v0,base=measure(unit,t,track)
   v,r=measure(data,t,track)
   obs=r/base-1
   args=(profile,v,c0,cc)
   model=pred(*args)
   exact=pred(profile,v,cc,cc)
   simple=pred(*args,a=gradient)
   apparent=((1+obs)/(1+exact)-1)/((c0/cc-1)*v*v/(cc*cc-v*v))
   rows.append(dict(label=label,profile=profile,c0=c0,cc=cc,start=t,track=track,v=v,paired=obs*1e6,absppm=(r-1)*1e6,model=model*1e6,obsMinusModel=(obs-model)*1e6,chargedOnly=exact*1e6,gradient=simple*1e6,alpha=apparent))
 return rows
if __name__=='__main__':
 rows=[]
 for name in ['mixed','pure']:
  for c0,folder in [(.92,'slower'),(1.08,'split')]:rows+=compare('R545','../../round545/'+folder,name,c0,1)
 for c in (.98,1.02):
  rows+=compare('R557',f'../../round557/local/{c}','mixed',c,1)
  rows+=compare('R567',f'../../round567/neutral/{c}','mixed',1,c) or compare('R567',str(c),'mixed',1,c)
 with open('scores.csv','w') as file:
  wr=csv.DictWriter(file,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
 print('round family c0 cc v pairedppm modelppm misfitppm chargedppm gradppm alpha minAlpha maxAlpha')
 for i in range(0,len(rows),4):
  x=rows[i];q=[row['alpha'] for row in rows[i:i+4]]
  print(x['label'],x['profile'],x['c0'],x['cc'],*[round(float(y),6) for y in [x['v'],x['paired'],x['model'],x['obsMinusModel'],x['chargedOnly'],x['gradient'],x['alpha'],min(q),max(q)]])
