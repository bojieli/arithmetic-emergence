"""Post hoc mechanism diagnostic comparing measured overwrites with sums of standalone responses."""
from run import *
data={(int(h[0]),int(h[1]),int(h[2]),int(h[3])):pix for h,pix in read('0.bin')}
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm(x):return math.sqrt(sum(abs(p)**2 for p in x))
out=[]
for blank in (0,1):
 for t in (394,424,454):
  for a in range(1,5):
   actual,new,old=[data[blank,a,i,t] for i in (0,1,2)]
   combined=[x+y for x,y in zip(old,new)]
   difference=[x-y for x,y in zip(actual,combined)]
   qo=dot(old,old);qn=dot(new,new);cross=2*dot(old,new)
   q=dot(actual,actual);s=dot(combined,combined)
   assert abs(qo+qn+cross-s)<1e-11
   row=dict(blank=blank,a=a,t=t,actual=decode(q),sum_fields=decode(s),sum_squares=decode(qo+qn),relative_deviation=norm(difference)/norm(actual),old_new=norm(old)/norm(new),cross_ratio=abs(cross)/(abs(qo)+abs(qn)))
   print(blank,t,a,row['actual'],row['sum_fields'],row['sum_squares'],*[round(row[k],4) for k in ('relative_deviation','old_new','cross_ratio')])
   out.append(row)
Path('mixing.json').write_text(json.dumps(out,indent=1)+'\n')
