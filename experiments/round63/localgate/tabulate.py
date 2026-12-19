import json
from pathlib import Path
if __name__=='__main__':
    groups=json.loads(Path('results.json').read_text())
    bounds=json.loads(Path('margins.json').read_text())
    print('Group | N | Temporal | Pilot | Transport | Faithful | Joint | Max error | Min aperture | Gross switch % | Gross routing % | Residual % | Max jump')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:')
    for g in groups:
        axis='D' if g['axis'] else 'X'
        m=g['mode']
        case={99:'all',0:'none'}.get(m,str(abs(m))+(' local' if m<0 else ' global'))
        vals=[axis+' '+case,g['N'],g['hits']['temporal'],g['hits']['pilot'],g['transport'],g['faithful'],g['joint']]
        vals.extend('%.4g'%v for v in (g['worst_error'],g['min_aperture'],100*g['worst_switch_absolute'],
                  100*g['worst_route_absolute'],100*g['worst_peak_balance_residual'],g['worst_max_seam_distance']))
        print(' | '.join(map(str,vals)))
