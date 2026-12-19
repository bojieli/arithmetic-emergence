exec(open('score.py').read().split('for l in (10,20,30)')[0])
for s in (1,4):
 data=[list(map(float,l.split())) for l in open(f'phase{s}.txt')]
 energies=[list(map(float,l.split()))for l in open(f'energy{s}.txt')]
 for f in (0,1):
  E=[e for e in energies if e[1]==f]
  print('sub',s,'filter',f,'peak |phase|, max site error, instant dE, forward drift, inverse, common, altered reverse drift')
  print(*[max(abs(e[i])for e in E)for i in range(2,9)])
  R=[[sum(compute(8000,2700,r[6:9]))/8000 for r in data if r[1]==seed and r[2]==f]for seed in range(71,83)]
  assert all(len(a)==6 and a[1]==a[2] and a[0]==a[3]==a[5] for a in R)
  print('initial turn changed_final means',*[mean(a[i]for a in R)for i in [0,1,4]])
  print('above turn',sum(a[4]>a[1]for a in R),'above initial by .05',sum(a[4]>a[0]+.05 for a in R),'range vs initial',min(a[4]-a[0]for a in R),max(a[4]-a[0]for a in R))
