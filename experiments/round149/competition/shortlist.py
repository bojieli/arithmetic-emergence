from rank import *
jobs=[]
for kind,n in [('screen',45),('axis',36)]:
 data=json.load(open(kind+'.json'))
 assert len(data)==n
 for i in (4,5,6):
    z=max(data,key=lambda x:scores(x)[i])
    print(kind,i,scores(z))
    for M,L in [(24,120),(36,120),(36,180)]:
        candidate=[z['s'],z['mu'],M,L,4,z.get('sx',z['s']),z.get('mx',z['mu'])]
        if candidate not in jobs:jobs.append(candidate)
json.dump(jobs,open('heldjobs.json','w'),indent=1)
