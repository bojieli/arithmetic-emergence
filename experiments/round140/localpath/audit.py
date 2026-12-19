import json,math
z=json.load(open('summary.json'))
active=[t for t in z if t['target']<5]
silent=[t for t in z if t['target']==5]
def passed(t):
    p=t['event']
    return (p and t['target']==t['trigger'][0][1] and p['error']<.01 and p['enclosed']>=.5 and p['intensity']>=.5
        and t['minRotation']>0 and max(map(abs,t['microspeed']))<1 and max(map(abs,t['speed']))<1)
print(len(z),'runs',len(active),'active',sum(bool(passed(t)) for t in active),'all criteria')
print('silent',sum(t['singles']==0 for t in silent),'of',len(silent),'wrong unanimous',sum(t['wrong'] for t in active))
for key in ['drift','balance','negative','minRotation','peakFraction','maxglobaldifference','minimumAmplitude','qmin']:
    v=[t[key]for t in active];print(key,min(v),max(v))
for key in ['speed','microspeed']:
    v=[w for t in active for w in t[key]];print(key,min(v),max(v))
for key in active[0]['event']:
    v=[t['event'][key] for t in active if t['event']];print(key,min(v),max(v))
print('active misses',[(t['launch'],t['trigger'])for t in active if not passed(t)])
print('silent misses',[(t['launch'],t['trigger'])for t in silent if t['singles']])
