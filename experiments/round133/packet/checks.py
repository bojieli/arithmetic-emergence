from run import *
def analyze(data):
    d={(r['index'],r['law']):r for r in data['rows']}
    out={}
    for law in ('blend','full'):
        result={}
        for i,k in [(12,'mirror'),(13,'half'),(14,'weak'),(15,'narrow'),(16,'reverse')]:
            if (i,law) not in d:continue
            result[k]={}
            for obs in ('phase','deltaP','bend','power_bend','nu','speed'):
                scale=.5 if k=='half' and obs in ('phase','deltaP','bend','power_bend') else -1 if (k=='mirror' and obs in ('deltaP','bend','power_bend')) or (k=='reverse' and obs=='speed') else 1
                t=[q[obs]/(p[obs]*scale) for q,p in zip(d[i,law]['components'],d[6,law]['components'])]
                result[k][obs]=dict(ratio=t,error=max(abs(x-1) for x in t))
        out[law]=result
    for n,group in [(8,[8,9,10,11]),(16,[17,18,19])]:
        out[str(n)]={}
        for law in ('blend','full'):
            arr=[]
            for i in group:
                if (i,law) in d:
                    row=d[i,law]
                    for x in row['components']:
                        a=x['obs'];s=1-row['beta']**2
                        arr.append(dict(index=i,r=x['r'],beta=row['beta'],clock=a['clock']/g,impulse=a['impulse']/g,
                            ratio=a['impulse']/a['clock'],kinematic=x['nu']/x['omega'],limit=s))
            if arr:out[str(n)][law]=arr
    m=[x for (i,law),r in d.items() if i<12 for x in r['components']]
    out['primary']=dict(clock_to_impulse_identity=span([x['obs']['impulse']/x['obs']['clock']/(x['nu']/x['omega']) for x in m]),
        detector_carrier_rate=span([x['nu']/x['carrier_rate'] for x in m]),winding_step=max(max(abs(y-z) for y,z in zip(x['traces']['phase'],x['traces']['phase'][1:])) for x in m))
    out['gap']=max(abs(x['speed22']-x['speed18']) for c in schedule() for x in c['modes'])
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    data=evaluate(True) if partial else json.loads(Path('results.json').read_text())
    out=analyze(data)
    if not partial:Path('checks.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    for law in ['blend','full']:
        print(law,{k:[round(v[z]['error'],8) for z in ['phase','deltaP','bend']] for k,v in out[law].items()})
    print(out['primary'],out['gap'])
