import json
from pathlib import Path
if __name__=='__main__':
    groups=json.loads(Path('results.json').read_text())
    bounds=json.loads(Path('margins.json').read_text())
    print('Axis, R, auxiliary | N | Temporal | Pilot | Transport | Faithful | Strong | Max error | Min aperture | Gross % | Residual % | Temporal radius % | Pilot bound %')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:')
    for g,b in zip(groups,bounds):
        axis='D' if g['axis'] else 'X'
        m=g['mode']
        assert (b['axis'],b['mode'])==(g['axis'],m)
        case=str(abs(m)%100)+(' copy' if m>0 else ' zero')+(' fixed' if abs(m)>100 else '')
        vals=[axis+' '+case,g['N'],g['hits']['temporal'],g['hits']['pilot'],g['transport'],g['faithful'],g['strong']]
        vals.extend('%.4g'%v for v in (g['worst_error'],g['min_aperture'],100*g['worst_combined_gross_in_signal_units'],
                  100*g['worst_peak_balance_residual'],100*b['temporal_radius'],100*b['pilot_lower_bound']))
        print(' | '.join(map(str,vals)))
