from pathlib import Path
rows=[[] for _ in range(4)]
for h in ['.016','.008','.032','.004']:
 for kap,width in [('.8',10),('.4',10),('0',10),('.8',16),('-.8',10),('.4',16)]:
    for m in [0,2,1]:
        for k in [1,2]:
            if h=='.004' and (m==1 or (kap,width) not in [('.8',10),('.4',10),('.8',16)]):continue
            lane=k-1 if m==0 else 2 if m==2 else 3
            if h=='.004' and m==2 and k==2:lane=3
            rows[lane].append(f'{m} {k} {h} {kap} {width}')
for j,row in enumerate(rows):
    Path(f'lane{j}.txt').write_text('\n'.join(row)+'\n')
    print(j,len(row))
