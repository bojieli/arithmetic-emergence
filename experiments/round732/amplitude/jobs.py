from pathlib import Path
for i in range(4):
 k=i%2+1;m=[.3594356706798569,.4156269377774533][k-1]
 with open(f'lane{i}.txt','w') as f:
  for h in ['.008','.004']:
   for amp in ['.001','.003','.01','.03']:
    for r in [0,1.6]:print(2*(i//2),k,h,format(r*m,'.14g'),format(5.5/m,'.14g'),'.5',amp,file=f)
