import json
print('run t E0 Y0 dE dQ dI dE50')
groups={}
for l in open('data.jsonl'):
 a,r=json.loads(l)
 name=a['out'].split('/')[-1]
 assert all(v[0]==4*i for i,v in enumerate(r))
 def width(y):
    f=[x for x in y if x is not None]
    return max(f)-min(f)
 vals=[width(y) for y in list(zip(*r))[1:5]]
 print(name,r[-1][0],*[round(v,7) for v in (r[0][1],r[0][-1],*vals)])
 if r[-1][0]==1200:groups[name]=vals
for name,v in groups.items():
 if name.endswith('_4') and name[:-1]+'1' in groups:
    u=groups[name[:-1]+'1']
    print(name,'suppression Q, E50',*[round(u[j]/v[j],3) for j in (1,3)])
