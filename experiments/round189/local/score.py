from acquire import *
from predict import panels,delta,dot
from collections import Counter
import cmath
e=lambda j:cmath.exp(1j*delta*j)
theta=cmath.exp(.181j)
norm=.032*.1**2
library={(a,b):e(a)+theta*e(b)for a in range(5)for b in range(5)}
levels={a:abs(library[a,0])for a in range(5)}
def nearest(v,lib):
 k=min(lib,key=lambda k:abs(lib[k]-v))
 return k if abs(lib[k]-v)<.09 else None
def read(z,w):
 data=[z[99]]if len(w)==1 else z[:len(w)]
 y=sum(h*x for h,x in zip(w,data))/norm
 return y,nearest(y,library),nearest(abs(y),levels)
def extract(raw):
 v=array.array('d',raw)
 for i in range(0,len(v),2001):
  z=list(map(complex,v[i:i+2000:2],v[i+1:i+2000:2]))
  yield [z[k::5]for k in range(5)],v[i+2000]
def evalset(jobs,raw,filters):
 rows=list(extract(raw));assert len(rows)==len(jobs)
 print('count, peak',len(jobs),max(r[1]for r in rows))
 out={}
 for tag,sol in filters.items():
  p=next(i for i,n in enumerate(panels)if tag.startswith(n))
  w=sol['w']
  pred=[read(row[p],w)for row,_ in rows]
  cnt=Counter();err=[];fake=[];amp=[];margins=[]
  for job,(z,y,r)in zip(jobs,pred):
   a,b,c,d=job[:4];m=job[6]if job[8]else 0
   t=(a*b%5,c*d%5);dif=(t[0]-t[1])%5
   if m==15:
    cnt['ok']+=y==t;cnt['bad']+=y!=None and y!=t;cnt['blank']+=y==None
    cnt['radial']+=r==dif;cnt['radialwrong']+=r!=None and r!=dif
    err.append(abs(z-library[t]));margins.append(.09-err[-1])
   else:
    cnt['false'+str(m)]+=y!=None
    cnt['rfalse']+=r!=None
    ideal={14:theta*e(t[1]),13:theta*e(t[1]),11:e(t[0]),7:e(t[0]),0:0j}[m]
    fake.append(abs(z-ideal))
    margins.append(min(abs(z-u)for u in library.values())-.09)
  x=dict(cnt,err=max(err),omissionerr=max(fake),margin=min(margins),tolerance=max(0,min(margins))*norm/sol['l1'])
  print(tag,*[x[k]for k in ['ok','bad','blank','radial','radialwrong','false14','false13','false11','false7','false0','rfalse']],*['%.5g'%x[k]for k in ['err','omissionerr','margin','tolerance']])
  out[tag]=x
 return out
if __name__=='__main__':
 fil=json.load(open('filter.json'))
 ans=evalset(design(),Path('frames.bin').read_bytes(),fil)
 Path('results.json').write_text(json.dumps(ans,separators=(',',':')))
