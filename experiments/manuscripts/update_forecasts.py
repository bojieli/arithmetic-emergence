from pathlib import Path
import csv,math
d=Path('../round1080/forecast')
pred={}
for line in (d/'predictions.log').read_text().splitlines():
 a=line.split()
 if len(a)<4 or a[0] not in ['forecast','split']:continue
 key=(dict(weak='l',mixed='m',pure='p')[a[1]],int(a[2]))
 if a[0]=='forecast':pred[key]=[float(a[-2])]
 else:pred[key].append(float(a[-4]))
print(pred)
obs={(r['q'],int(r['d'])):r for r in csv.DictReader(open('../round1079/scan/main.csv')) if float(r['dt'])==.02}
rows=[];errors=[]
for k in sorted(pred,key=lambda k:(k[1],k[0])):
 if k[1] not in (80,100,140,160):continue
 y,z=pred[k]
 a,b=float(obs[k]['unitPct']),float(obs[k]['second'])
 errors.append((a-y,b-z))
 rows.append(f"| {dict(l='W',m='M',p='P')[k[0]]} {k[1]} | {y:+.3f}% | {a:+.3f}% | {z:+.1f} | {b:+.1f} |".replace('-','−'))
assert len(rows)==12
for col,expected in zip(zip(*errors),(.043965,1.246814)):
 value=math.sqrt(sum(x*x for x in col)/len(col));print(value);assert abs(value-expected)<1e-6
p=Path('02-speed-clocks.md')
s=p.read_text().replace('seven held-out numerical experiments to 1.18','twelve held-out numerical experiments to 1.25')
s=s[:s.index('| W 80 |')]+'\n'.join(rows)+'''

Across these [twelve held-out comparisons](../round1080/forecast/measured12.log), the RMS forecast errors are .0440 percentage points for the complete trip and 1.247 μtime for the second interval. W crosses the 1% tolerance between widths 80 and 100 as predicted. All four M cases pass the whole-trip comparison and exceed the analytic second-half limit in the numerical records. For M at width 100, the coefficient required to satisfy all late bounds is at least .104895, while 1% whole-trip agreement for M requires at most .064560 (.059072 across all three). The [numerical plane control](../round1079/scan/report.md) gives a conservative error scale of 19.59 μtime at width 80, larger than M’s +15.54. The width-140 and width-160 excesses exceed 62 μtime against controls of 4.06 and 2.80. Width 120 informed development. The twelve tests share preparations and algorithms and quantify transfer within this family.

'''+s[s.index('## 7. Interpretation'):]
p.write_text(s.replace('the seven rows above','the twelve rows above'))
p=Path('04-x-article.md')
s=p.read_text().replace('Across the first seven comparisons, the predicted second-half discrepancies differed from the measured values by 1.18','Across all twelve planned comparisons, the predicted second-half discrepancies differed from the measured values by 1.25').replace('The calculation also predicted how the complete-trip errors would change as the applied waves became more gradual.', 'For the weak clock, the calculation predicted that increasing the duration of each change in the applied wave from 80 to 100 time units would bring the complete-trip error below 1%. The measured error fell from 1.28% to 0.565%.')
p.write_text(s)
p=Path('README.md');p.write_text(p.read_text().replace('the first seven held-out runs','all twelve held-out runs').replace('measured.log','measured12.log'))
