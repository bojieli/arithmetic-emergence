from statistics import mean
print('r sub dHx dHm dHbin dHe dK dU dE')
for r in (1,0):
 G=[list(map(float,x.split()))for x in open('raw%d.txt'%r)]
 for sub in (1,2,4,8):
  a=[x for x in G if x[2:5]==[1,.5,sub]]
  before=[x for x in a if x[5]==0]
  late=[x for x in a if x[5]>=80]
  assert len(before)==8 and len(late)==88
  print(r,sub,*['%.9g'%(mean(x[i]for x in late)-mean(x[i]for x in before))for i in range(8,15)])
