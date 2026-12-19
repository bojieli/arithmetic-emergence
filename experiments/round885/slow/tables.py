from score import *
for tag in periods:
 print('##',tag,'\n')
 print('| s | Duration / P | Area magnitude | Carrier ppm | Trend ppm | Phase intercept (µt) | Ring (µt) | Carrier / area | Phase / area | Ring / area |')
 print('|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
 for q in csv.DictReader(open('score.csv')):
  if q['window']!='main' or q['tag']!=tag or float(q['h'])!=4 or float(q['dt'])!=.125:continue
  print('|',' | '.join(f'{float(q[k]):.5g}' for k in ['s','breaths','area','peak_ppm','trend','phase_end','ring','drift_over_area','phase_over_area','ring_over_area']),'|')
 print()
