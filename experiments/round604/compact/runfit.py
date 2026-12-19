from empirical import *
from simple import learn,estimate
p,y=known()
data=np.load('blind.npz')['raw']
f=learn(p,y)
with open('center.csv','w') as out:
    print('case,analytic,calibrated',file=out)
    for i,a in enumerate(data.transpose(2,0,1)):
        print(i,estimate(a[:,1]),f(a[:,1]),sep=',',file=out)
for prior in ['raw','cal','linear']:
    m=Response()
    if prior=='cal':m.correct(p,y,3)
    if prior=='linear':update(m,p,y,1,3)
    for i,a in enumerate(data.transpose(2,0,1)):
        for tag,ids in [('minus',[0]),('plus',[2]),('poles',[0,2]),('me',[0,3]),('all',[0,1,2,3]),('origin',[1])]:
            print('compact_'+prior+'_'+tag,i,*infer(m,a,ids,1,True),flush=True)
