from run import *
triples=[(0,0,0),(1,2,1),(2,4,2),(3,1,3),(4,3,4),(4,0,0),(0,1,2),(1,3,3),(2,2,4),(3,4,1)]
J=[]
for i,(a,b,v)in enumerate(triples):
 J.append(('full%d'%i,(0,26.2,34),makejob(a,b,v,175211+1009*i),60 if i==2 else 40))
for i,(a,b,v)in enumerate([(2,4,3),(4,0,0)]):
 for n,(m,g)in enumerate([(10,.032),(3,.032),(9,.032),(11,0.)]):
  J.append(('ctl%d%d'%(i,n),(0,26.2,34),makejob(a,b,v,285013+1217*len(J),m,g),40))
if __name__=='__main__':run(J)
