from pathlib import Path
import tempfile,subprocess,json,concurrent.futures
with tempfile.TemporaryDirectory() as d:
    exe=d+'/model'
    subprocess.run(['c++','-std=c++17','-O3','system.cpp','-o',exe],check=True)
    def run(case):
        out=subprocess.check_output([exe,*map(str,case)],text=True)
        print(out.strip(),flush=True)
        return dict(zip('R I eps residual center clock30 optical W Y point tau centroid core last_center energy max_error'.split(),map(float,out.split())))
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        rows=list(pool.map(run,[(r,.07,e) for r in [16,32,64,96] for e in (0,1e-5)]+[(64,.07,.000001),(64,.07,.0001),(64,.07,.001),(64,0,0),(64,.035,0)]))
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')

assert max(x["residual"] for x in rows)<1e-10
assert all(x["core"]>.99 for x in rows if x["centroid"]>0)
assert rows[10]["centroid"]==-1
assert max(x["max_error"] for x in rows)<2e-7
for x in rows[6:8]:
    assert abs(x["W"]-x["optical"])<.001 and abs(x["Y"]-x["optical"])<.007
assert abs(rows[6]["centroid"]-rows[6]["point"])<.02
