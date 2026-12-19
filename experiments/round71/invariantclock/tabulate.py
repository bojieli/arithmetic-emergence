from pathlib import Path
import json
def lab(g):
    return ('X' if not g['axis'] else 'D')+(' global' if g['setting']=='global' else '')+' '+('1/'+str(round(1/g['kappa'])) if g['kappa'] else '0')
if __name__=='__main__':
    G=sorted(json.loads(Path('results.json').read_text()),key=lambda g:(g['setting'],g['axis'],g['kappa']))
    print('Cases | N | Gate | Local joint | C1 joint | C3 joint | C1 joint + support | C3 joint + support | Peak local | Peak C1 | Peak C3')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:')
    for g in G:
        A=g['first'];B=g['third']
        row=[lab(g),g['N'],g['strong'],g['combined'],A['combined'],B['combined'],A['robust'],B['robust']]
        row+=['%.4g'%x for x in (g['max_clock_error'],A['lag'],B['lag'])]
        print(' | '.join(map(str,row)))
    print('\n### Cancellation and exterior influence\n')
    print('Cases | Moment | Min coherence | Max outside share | Max outside ratio | Deletion angle | Interior lag | Min radius | Min step | Max step')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:|---:')
    for g in G:
        for m in ('first','third'):
            row=[lab(g),m]+['%.4g'%g[m][k] for k in ('cancellation_ratio','outside','external_fraction','external_angle',
                           'interior_lag','min_radius','min_step','max_step')]
            print(' | '.join(row))
