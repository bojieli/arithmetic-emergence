from verify import *
def extend(y,x,p,F):
 result=PchipInterpolator(x,p,extrapolate=False)(np.minimum(y,x[-1]))
 over=y>x[-1]
 if over.any():result[over]+=F(y[over])-F(x[-1])
 return result
def run(group,names):
 D=[raw(k) for k in cases['joint']]
 rest=PchipInterpolator(*D[0],extrapolate=False)
 output=[]
 for tag in names:
  p,t=get(group+':'+tag if group!='base' else tag)
  mask=p<=D[0][0][-1];x=p[mask]
  methods={label:np.mean([extend(x,*D[k],rest) for k in idx],axis=0) for label,idx in {'rest':[0],'slow':[0,1],'fast':[0,2],'all':[0,1,2]}.items()}
  for label,y in methods.items():
   assert np.isfinite(y).all() and min(np.diff(y))>0
   w,i,j,v,n=table_score(y,t[mask])
   output.append(dict(group=group,record=tag,method=label,covered=len(x),worst=w,signed=v,i=i+2000,j=j+2000,count=n))
   print(group,tag,label,len(x),round(w,5),i+2000,j+2000)
 with open(group+'-means.csv','w') as g:
  x=csv.DictWriter(g,fieldnames=output[0]);x.writeheader();x.writerows(output)
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
