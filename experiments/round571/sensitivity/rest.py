from compare import *
def score(label,f,lo,hi,start=200,key='phase'):
 unit=traces('../../round557/local/1.00',f) or traces('../../round518/breath/r503_4',f)
 data=[traces(d,f) for d in (lo,hi)]
 if not all(data):return
 t=np.arange(start,2051)
 rate=lambda d:np.polyfit(t,d[0][key][t],1)[0]
 a,b=[rate(d)/rate(unit)-1 for d in data]
 span=.16 if label=='R545' else .04
 pred=3*alpha[f] if label!='R567' else .08439533662188725
 print(label,f,start,key,'minus_ppm %.4f plus_ppm %.4f slope %.8f predicted %.8f err_pct %.5f'%(1e6*a,1e6*b,(b-a)/span,pred,100*((b-a)/span/pred-1)))
for t in (200,400):
 for k in ('phase','pc'):
  for f in ('pure','mixed'):
   score('R545',f,'../../round545/slower','../../round545/split',t,k)
  score('R557','mixed','../../round557/local/0.98','../../round557/local/1.02',t,k)
  root='../../round567/neutral/' if traces('../../round567/neutral/0.98','mixed') else ''
  score('R567','mixed',root+'0.98',root+'1.02',t,k)
