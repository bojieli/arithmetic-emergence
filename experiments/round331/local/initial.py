import random
src=open('constraint.py').read().split('for n in (4,')[0]
exec(src.replace("s=0'),","s=0').replace('[0,1,2]','[0,1,2,3]'),").replace('sym!=2','sym<2').replace('if sym else','if sym in (1,2) else'))
rng=random.Random(33179)
for i in range(48):
 vs=[tuple(rng.uniform(-.6,.6)for j in range(3))for k in range(4)]
 signs=rng.choices([-1,1],k=4)
 for n in (32,64,128):
  for pol in (-1,0,1):
   gap,err,rows=E.run(n,0,vs,signs,pol)
   for row in rows:print(n,pol,i,0,gap,*row)
