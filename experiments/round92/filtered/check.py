from pathlib import Path
import json
d=json.loads(Path('results.json').read_text())
for x in json.loads(Path('../../round91/late/results.json').read_text()):
 z=next(y for y in d if y['n']==x['n'] and y['ppm']==x['ppm'] and y['t']==x['t'] and y['method']=='raw')
 assert z['rows']==x['rows']
print('Both earlier sizes reproduce all arithmetic and unfiltered gradient measurements')
