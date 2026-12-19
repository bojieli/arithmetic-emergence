import json
data=json.load(open('results.json'))
for name in ['source','box','wide','highcut','highbox','kg','positive','narrow','broad','low','high','quadratic']:
 a=data[name]
 print(name,'pairwise phase rms and held rms',[(k,round(v['rms'],6),round(v['heldrms'],6))for k,v in a['pairs'].items()])
 for z in a['rows'][1:5]:
  print(*(round(z.get(k) if z.get(k) is not None else -99,7)for k in ['k','predictedDelay','observedDelay','delayShare','ageError','nullError','noSlowError','phaseLag','predictedLag','bias','maxSeparation','frozenAgeError']))
