def verify():
    data=[check(n,z)for n,z in [(72,32),(96,64),(128,96)]]
    y=data[-1]
    err=max(abs(a-b) for trial in data[:-1]for x,t in zip(trial['steps'],y['steps']) for a,b in zip(x,t))
    assert err<1.e-10
    phase_floor=min(row[2]**2*row[3]for row in y['steps'])
    w=hypot(mass,speed*cut)
    phase_bound=phase_floor-(w-mass)**2*w*y['power']*cut**3/3*.05**2/8
    assert phase_bound>0 and min(y['lower'])>.55
    hi=limit(100000)
    assert hi['half_time_limit']<24.25
    scores={}
    for name in ('test','match'):
        rows=json.loads(Path(name+'.json').read_text())
        for key,case in rows.items():
            scores[key]=min(case['times'][t][field]for field in ('intensity','charge')for t in ('29.4','30.3','38.4','39.3'))
    out=dict(continuum=data,agreement=err,origin_phase_product_min=phase_bound,duration=hi,discrete_floor=scores)
    Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
    print('Recorded endpoint intensity and charge',*y['steps'][-1][:2])
    print('Between-sample lower bounds',*y['lower'])
    print('Lower bound for phase numerator',phase_bound)
    print('Total time above 50% bounded by',hi['half_time_limit'])
    print('Four-time lattice scores from archives',scores)
if __name__=='__main__':verify()
