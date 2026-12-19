from pathlib import Path
q=[[] for _ in range(4)]
for k in range(4):
 for row in Path(f'large{k}').read_text().splitlines():
  z=row.split()
  if z[0]=='linear' or z[1]=='1' or (z[1]=='4' and z[0]=='peak'):continue
  z[3:5]=['.5','.05']
  q[sum(map(len,q))%4].append(' '.join(z))
for k,a in enumerate(q):Path(f'check{k}').write_text('\n'.join(a)+'\n')
