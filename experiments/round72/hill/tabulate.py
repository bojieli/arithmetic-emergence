import json
from pathlib import Path
if __name__=='__main__':
    R=json.loads(Path('results.json').read_text())
    D={(g['v'],g['eps'],g['dt'],g['i']):g for g in R['trials']}
    print('κ | Pred 60 | Measured 60 | Small 60 | Pred 120 | Measured 120 | Small 120 | Small 120/60 | Half-step change at 60')
    print('---|---:|---:|---:|---:|---:|---:|---:|---:')
    for i in range(9):
        A=D[.35,.004,.2,i];B=D[.35,.00004,.2,i]
        row=['%.9g'%A['k']]+['%.5g'%q for q in (A['samples'][12]['predicted'],A['G60'],B['G60'],
               A['samples'][24]['predicted'],A['G120'],B['G120'],B['ratio'])]
        row.append('%.2f%%'%(100*R['half_step_fractional'][str(i)]) if str(i) in R['half_step_fractional'] else '—')
        print(' | '.join(row))
    print('\n### Forecast errors across the nine held-out couplings\n')
    print('Speed | Tag | Time | Median % | Worst % | Strict decline | Edge ratio | Accuracy pass')
    print('---:|---:|---:|---:|---:|---:|---:|---:')
    for g in R['groups']:
        for t,v in g['tests'].items():
            print(' | '.join(map(str,[g['v'],g['eps'],t,'%.3f'%(100*v['median']),'%.3f'%(100*v['worst']),
                 v['descending'],'%.5g'%v['comparison'],v['accuracy_ok']])))
