from forecast import *
v=json.load(open('results.json'))
print('absolute errors',v['max_field'],v['launch_error'])
for name,z in v['summary'].items():
    print(name,'raw q/h/l/u',*[f"{z[k][j]:.6g}" for k in ('plus','minus') for j in ('q','high','lower','upper')])
    print('empty',name,z['odd']['empty'],z['random']['empty'])
def records():
    with open('curves.jsonl') as f:
        for l in f:yield json.loads(l)
for i,(name,*_) in enumerate(cases):
    z=[x for x in records() if x['case']==i and x['period']==P and x['group']==0]
    print(name,'raw sign successful',sum(all(x['plus'][k]*x['minus'][k]<0 for k in ('q','lower','upper')) for x in z))
