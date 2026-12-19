from pathlib import Path
f=Path('../../round583/continuous')
ref={}
for name in ['prediction.txt','bias_prediction.txt']:
 for row in (f/name).read_text().splitlines():
    i,k,*v=row.split()
    ref[k,i]=v
for row in open('selftest.txt'):
    k,i,*v=row.split()
    assert ref[k,i]==v[:len(ref[k,i])]
print('All R583 score columns match')
