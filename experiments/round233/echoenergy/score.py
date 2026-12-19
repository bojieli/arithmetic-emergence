from estimate import *
from statistics import median
from reference import k,J
refs=[list(map(float,l.split()))for l in open('reference.txt')]
est=json.load(open('estimates.json'))
hist=[pulse(json.loads(l))for l in open('../../round227/joint/fresh.jsonl')]
assert len(refs)==len(hist)==len(est)==96
print('reference',min(x[0]for x in refs),max(x[0]for x in refs))
for i,row in enumerate(zip(*est)):
 err=[abs(e/v[0]-1)for e,v in zip(row,refs)]
 print([9,19,29][i//3],['raw','Fejer','binomial'][i%3],sum(e<.01 for e in err),median(err),max(err))
print('moment discrepancies',max(abs(x[1]-6*(k+J)) for x in refs),max(abs(x[2]-36*(k+J)**2-6*(k*k+J*J)) for x in refs))
print('largest discrepancy D',max(abs(D(u,j)-x[j+2])for u,x in zip(hist,refs) for j in range(1,30)))
