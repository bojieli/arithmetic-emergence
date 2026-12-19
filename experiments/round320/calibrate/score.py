from choose import *
scores=json.loads(Path('test.json').read_text())
noise=json.loads(Path('noise.json').read_text())
tol=json.loads(Path('design.json').read_text())['threshold']
for k,g in scores.items():
 stride,method,label=k.split('/')
 tags0=g['rows']
 assert g['missing']==['00000']
 p=tags0[r['ref']]['test'];m=tags0[g['closest']]['test'];j=tags0['mimic']['test']
 assert m>tol and j>tol
 if method!='trap' or stride=='1':assert p<=tol
 if label=='equal':print(stride,method,p,m,j)
for k,rows in noise.items():
 print(k,min(v['threshold'] for v in rows.values()),max(v['condition'] for v in rows.values()))
