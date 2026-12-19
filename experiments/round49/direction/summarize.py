import json,math
from pathlib import Path
modes=['Arithmetic','Flat, magnetic','Irregular','Flat, ordinary']
dirs=['W','X','Diagonal']
for stage in ('screen','validation'):
    obj=json.load(open(stage+'.json'))
    data=obj['runs']
    heads=['Graph and preparation','Direction','Launch','Transport','Bit','Clock','Min joint core share of times','Min margin success share','Min correct share','Max phase step','Max rate departure','Max clock separation']
    lines=['# '+stage.title()+' results','', 'A gate receives one point per sign. A joint pass requires two points in each of the three gates. The last six columns show the less favorable sign for each metric. Rates in failed clock tests are numerical diagnostics and may be meaningless when the tag vanishes.','', '| '+' | '.join(heads)+' |','|'+'---|'*len(heads)]
    for a in data:
        s=a['samples']
        gates=[sum(b[k] for b in s) for k in ('transport','binary','clock')]
        metrics=[min(b[k] for b in s) for k in ('core','robust','correct')]+[max(b['maxstep'] for b in s),max(abs(b[k]-b['P_clipped']) for b in s for k in ('carrier','tag')),max(abs(b['differential']) for b in s)]
        cells=[modes[a['mode']],dirs[a['axis']],a['v'],*gates,*[f'{x:.5f}' for x in metrics]]
        lines.append('| '+' | '.join(map(str,cells))+' |')
    Path(stage+'.md').write_text('\n'.join(lines)+'\n')
    print(stage, len(data),sum(a['passed'] for a in data),[sum(all(b[k] for b in a['samples']) for a in data) for k in ('transport','binary','clock')])
    for a in data:
        if a['passed']:
            print(a['mode'],a['axis'],a['v'],a['samples'])
