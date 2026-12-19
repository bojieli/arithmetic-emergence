from pathlib import Path
import json
def label(g):
    return ('X' if not g['axis'] else 'D')+' '+g['setting']+' '+('1/'+str(round(1/g['kappa'])) if g['kappa'] else '0')
if __name__=='__main__':
    G=sorted(json.loads(Path('results.json').read_text()),key=lambda g:(g['setting'],g['axis'],g['kappa']))
    print('Axis, launch or routing, κ | N | Temporal | Pilot | Move | Gate | Local clock | Both | Post | Worst error | Peak lag | Post lag | Ref gain | Ref speed')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:')
    for g in G:
        t=g['trials'][0]
        row=[label(g),g['N'],g['hits']['temporal'],g['hits']['pilot'],g['transport'],g['strong'],g['clock'],g['combined'],g['post']]
        row+=['%.4g'%x for x in (g['worst_error'],g['max_clock_error'],g['max_post'],t['ref_tag_gain'],t['ref_speed'])]
        print(' | '.join(map(str,row)))
    print('\n### Decomposition and ideal operation controls\n')
    print('Axis, launch or routing, κ | Ideal temporal /5 | Min gain | Max gain | Gain RMS | Rotation RMS | Shape RMS | Corrected max | Gross work % | Residual %')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:|---:')
    for g in G:
        ts=g['trials']
        assert len({t['ideal_all'] for t in ts})==1
        row=[label(g),ts[0]['ideal_all']]
        row+=['%.4g'%x for x in (min(t['gain'] for t in ts),max(t['gain'] for t in ts),
             *[g['mean_components'][k]**.5 for k in ('gain_sq','phase_sq','shape_sq')],
             max(t['gain_phase_corrected'] for t in ts),100*g['worst_route_absolute'],100*g['worst_peak_balance_residual'])]
        print(' | '.join(map(str,row)))
