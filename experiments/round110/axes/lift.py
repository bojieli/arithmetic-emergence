import subprocess,tempfile,json
from pathlib import Path
with tempfile.TemporaryDirectory() as t:
 exe=t+'/lift'
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','lift.cpp','-o',exe],check=True)
 data=subprocess.check_output([exe],text=True)
rows=[dict(zip(['q','share','tick','field_error','extra_error','extra_max','fibre_difference'],map(float,line.split()))) for line in data.splitlines()]
assert len(rows)==48
for k in ('field_error','extra_error','extra_max','fibre_difference'):
 vals=[abs(r[k]) for r in rows if k!='fibre_difference' or r['tick']==1]
 print(k,min(vals),max(vals))
Path('lift.json').write_text(json.dumps(rows,indent=2)+'\n')
