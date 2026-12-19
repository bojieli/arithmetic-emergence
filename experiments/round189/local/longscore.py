from score import *
from fresh import extended
def readframes(fn,n):
 row=array.array('d',Path(fn).read_bytes())
 assert len(row)==1150*(2*n+1)
 for i in range(0,len(row),2*n+1):
  yield list(map(complex,row[i:i+2*n:2],row[i+1:i+2*n:2])),row[i+2*n]
def evaluate(name,h,n):
 jobs=extended(h)
 data=list(readframes(name+'.bin',n))
 print('peak',max(x[1]for x in data))
 out={}
 for key,sol in json.load(open('long.json')).items():
  if int(key)>n:continue
  w=sol['w']; cnt=Counter();active=[];null=[];margins=[];logs=[]
  for (z,_),j in zip(data,jobs):
   y=sum(t*r for t,r in zip(z,w))/(.032*h*h)
   pair=nearest(y,library);difference=nearest(abs(y),levels)
   a,b,c,d=j[:4];m=j[6] if j[8] else 0;t=(a*b%5,c*d%5);u=(t[0]-t[1])%5
   if m==15:
    cnt['ok']+=pair==t;cnt['bad']+=pair!=None and pair!=t;cnt['blank']+=pair==None
    cnt['radial']+=difference==u;cnt['radialwrong']+=difference!=None and difference!=u
    active.append(abs(y-library[t]));margins.append(.09-active[-1])
   else:
    cnt['false'+str(m)]+=pair!=None;cnt['rfalse']+=difference!=None
    ideal={14:theta*e(t[1]),13:theta*e(t[1]),11:e(t[0]),7:e(t[0]),0:0j}[m]
    null.append(abs(y-ideal))
    margins.append(min(abs(y-v)for v in library.values())-.09)
   logs.append([y.real,y.imag,pair,difference])
  x=dict(cnt,err=max(active),omissionerr=max(null),margin=min(margins),tolerance=max(0,min(margins))*.032*h*h/sol['l1'])
  print(name,key,*[x[k]for k in ['ok','bad','blank','radial','radialwrong','false14','false13','false11','false7','false0','rfalse']],*['%.6g'%x[k]for k in ['err','omissionerr','margin','tolerance']])
  out[key]=[x,logs]
 return out
if __name__=='__main__':
 results={tag:evaluate(tag,h,n) for tag,h,n in [('extended',.1,400),('weak',.05,200)]}
 Path('longresults.json').write_text(json.dumps(results,separators=(',',':')))
