"""Check that the thesis comparisons are tied to the archived observations."""
from pathlib import Path
import json,csv,hashlib,math
D=Path(__file__).resolve().parent
def js(p):return json.loads((D/p).read_text())
def table(p):
    with (D/p).open() as f:return list(csv.DictReader(f))
r=js('fast.json')
assert js('quotients.json')['ring']['7']==js('../observables/results.json')['counts']['trace_classes_by_length'][:-1]
assert js('../next/dual/offsets.json')[1]['mean']==13
assert js('../next/dual/offsets.json')[1]['variance']==3
assert js('../next/dual/dual.json')['aligned']==81
assert js('../next/shears/results.json')['exact']['521']['cross']['signed']==1089
pump=next(x for x in table('../next/transport/wave.csv') if x['design']=='0' and float(x['T'])==0 and x['cycles']=='3' and x['n']=='256')
assert abs(float(pump['mean'])-3)<1e-7 and abs(float(pump['target_prob'])-.06847)<.00001
stat=next(x for x in table('../next/static/static.csv') if x['type']=='0' and x['t']=='1' and x['R']=='512' and x['N']=='65536')
assert abs(float(stat['mean']))<1e-8 and abs(float(stat['fidelity'])-.9973944)<1e-7
assert all(x['enabled']+x['blocked']==23 for x in js('dimensions.json'))
assert sum(x['enabled'] for x in js('dimensions.json'))==271
assert sum(x['triples'] for x in r['blind'])==2349
assert sum(x['found'] for x in r['blind'])==18
assert all(x['found']==(x['routing'] in ['231','312','321']) for x in r['blind'])
assert [sum(x[k] for x in r['compiler']) for k in ['enabled','blocked','products','nested']]==[10698,1824,112374,112374]
print('Prior numerical comparisons and new sample counts checked')
