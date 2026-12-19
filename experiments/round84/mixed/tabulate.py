from pathlib import Path
import json
for item in json.loads(Path('results.json').read_text())[:1]:
    print('Twist | b | Measured RMS | Predicted RMS | Relative error % | Largest term alone error %')
    print('---|---:|---:|---:|---:|---:')
    for t in item['cases']:
        if t['config']!=0:continue
        print(' | '.join(map(str,[str(t['q'])+(' minus 1' if t['difference'] else ''),t['b'],'%.6g'%t['measured'],'%.6g'%t['predicted'],'%.5g'%(100*t['relative']),'%.4g'%(100*t['dominant_relative'])])))
