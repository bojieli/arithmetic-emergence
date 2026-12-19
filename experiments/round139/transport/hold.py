from assess import *
v=json.load(open('validation.json'))
p=[(j,r)for j,r in json.load(open('focus.json'))if j[-1]]
for tag,group in [('forward',[x for x in v if x[0][0]==8 and x[0][1]==1 and x[0][4]==1]),('reverse',[x for x in v if x[0][4]==-1]),('twist',[x for x in v if x[0][1]==-1]),('fine',[x for x in v if x[0][0]==16])]:
 print(tag)
 if tag!='fine':group+= [x for x in p if x[0][4]==0]
 audit(group)
 for i in range(3):
  nwrong=nbad=nabs=0
  for j,r in group:
   d,q,a,b,s,l,g,L,ca,f=j;target=q*a*b%5 if min(a,b)>=0 and g else 5
   z=[detect(x,i)for x in r];y=first(z,3)[1]
   nwrong+=y!=target
   nabs+=y==5 and target!=5
   nbad+=any(k!=target and k!=5 for k in z)
  print(i,'triple mismatch',nwrong,'miss',nabs,'any wrong',nbad)
