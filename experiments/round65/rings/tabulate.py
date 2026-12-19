import json
from pathlib import Path
if __name__=='__main__':
    groups=json.loads(Path('results.json').read_text())
    print('Axis R S | N | Temporal | Pilot | Transport | Strong | Worst error | Pilot speed | Signal speed | Regional % | Exterior route % | Exterior switch % | Residual %')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:')
    for g in groups:
        axis='D' if g['axis'] else 'X'
        R,S=divmod(g['mode'],100)
        speeds=[t['signal_speed'] for t in g['trials']]
        vref={t['ref_speed'] for t in g['trials']}
        assert len(vref)==1
        vals=[f'{axis} {R} {S}',g['N'],g['hits']['temporal'],g['hits']['pilot'],g['transport'],g['strong'],
              '%.4g'%g['worst_error'],'%.5f'%vref.pop(),'%.5f–%.5f'%(min(speeds),max(speeds))]
        vals.extend('%.4g'%(100*v) for v in (g['worst_regional_gross'],g['worst_exterior_route_absolute'],
                  g['worst_exterior_switch_absolute'],g['worst_peak_balance_residual']))
        print(' | '.join(map(str,vals)))
