"""Confirm completing the left wall bond changes only energy diagnostics."""
import json
a,b=(json.load(open(f+'.json'))for f in ('before_wall','results'))
for name in a:
    peak=0
    for mode,x in a[name]['modes'].items():
        y=b[name]['modes'][mode]
        for k in x:
            if 'Energy' not in k: assert x[k]==y[k]
        peak=max(peak,y['maxEnergyError'])
    print(name,peak,b[name]['modes']['full']['maxEnergyError'])
