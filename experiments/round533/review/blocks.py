import json
from pathlib import Path
root=Path('/public-tools/r452/runs')
def read(s):
    d=[json.loads(l) for l in (root/(s+'.light.jsonl')).open()]
    return [r for r in d if 'Ec25' in r]
a=read('y1j44')
print('run n max_absolute_E25_diff_vs_y1j44 count_mismatches_vs_y1j44 mean_E25_over_E0_5000_blocks')
for name in ('y1j44','y5j44sym','y5j44','j44','wide44','half44'):
    b=read(name)
    assert [y['t'] for y in b]==list(range(0,20001,100))
    print(name,len(b),max(abs(x['Ec25']-y['Ec25']) for x,y in zip(a,b)),sum(x['nl']!=y['nl'] for x,y in zip(a,b)),[round(sum(y['Ec25']/b[0]['E'] for y in b[i:i+50])/50,5) for i in range(0,200,50)])
