from pathlib import Path
rows=[[] for _ in range(4)]
for h,ratio in [('.008','.5'),('.008','.25'),('.016','.5'),('.004','.5'),('.004','.25')]:
 for m in (0,2,1):
    if m==1 and (ratio=='.25' or h=='.004'):continue
    for k,mass in enumerate([.3594356706798569,.4156269377774533],1):
        for r in (0,.8,1.6):
            lane=k-1+(2 if m==2 else 0)
            rows[lane].append(f'{m} {k} {h} {r*mass:.14g} {5.5/mass:.14g} {ratio}')
for i,row in enumerate(rows):
    Path(f'lane{i}.txt').write_text('\n'.join(row)+'\n')
    print(i,len(row))
