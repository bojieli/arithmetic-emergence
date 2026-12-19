from jobs import *
base=Path('../../round88/focus')
d=json.loads((base/'results.json').read_text())
selection=[]
for j in (0,8):
    passed=[x['i'] for x in d[j:j+8] if x['passed']][:4]
    if passed:selection.extend([j]+passed)
selection.append(-7)
cases=[]
for i in selection:
    original=json.loads((base/'cases.json').read_text())[abs(i)]
    m,n,t=(500,1280,2240) if abs(i)<8 else (540,1360,3616)
    c=job(True,.16 if i>=0 else -.16,original['width'],original['amp'],m,n,t)
    c.update(reference=i)
    cases.append(c)
Path('cases.json').write_text(json.dumps(cases,indent=1)+'\n')
Path('small.json').write_text(json.dumps([z for z in d if z['i'] in selection],indent=1)+'\n')
print(selection)
