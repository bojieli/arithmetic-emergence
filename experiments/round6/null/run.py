from pathlib import Path
import json,tempfile,subprocess,concurrent.futures
with tempfile.TemporaryDirectory() as t:
    exe=t+'/test'
    subprocess.run(['c++','-O3','-std=c++17','model.cpp','-o',exe],check=True)
    def pair(params):
        m,R=params
        def go(a):
            return [float(s) for s in subprocess.check_output([exe,str(a),str(m),str(R)],text=True).split()]
        a=go(4);b=go(5)
        return dict(m=m,R=R,clock_diff=a[4]-b[4],ray_diff=a[5]-b[5],curvature_diff=a[6]-b[6],max_drift=max(a[3],b[3]),rays=[a[5],b[5]])
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        scan=list(pool.map(pair,[(i/40,20) for i in range(16,33)]))
        j=next(i for i in range(1,len(scan)) if scan[i]['ray_diff']<0)
        lo,hi=scan[j-1],scan[j]
        assert lo['ray_diff']>0
        train=[]
        for _ in range(5):
            m=(lo['m']*hi['ray_diff']-hi['m']*lo['ray_diff'])/(hi['ray_diff']-lo['ray_diff'])
            z=pair((m,20));train.append(z)
            if z['ray_diff']>0:lo=z
            else:hi=z
        test=list(pool.map(pair,[(m,R) for R in (10,40,80)]))
    subprocess.run(['c++','-O3','-std=c++17','wave.cpp','-o',exe],check=True)
    def trace(mode):
        return [dict(zip('R mode energy max_drift clock ray peak_curvature W Y alt'.split(),map(float,r.split()))) for r in subprocess.check_output([exe,str(mode),str(m)],text=True).splitlines()]
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        a,b=pool.map(trace,[4,5])
    print(a,b)
    assert abs(a[-1]['W']-b[-1]['W'])<.005 and abs(a[-1]['Y']-b[-1]['Y'])<.02
    print(train[-1],test)
    assert abs(test[-1]['clock_diff'])>1 and abs(test[-1]['ray_diff'])<.005
Path('results.json').write_text(json.dumps(dict(scan=scan,train=train,test=test,pulses=[a,b]),indent=2)+'\n')
