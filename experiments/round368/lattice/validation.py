from analyze import *
rows=list(csv.DictReader(open('holdmetrics.csv')))
for title,group in [('primary',rows[:6]),('sensitivity',rows[6:])]:
 group=[r for r in group if r.get('delay')]
 if not group:continue
 print(title,'n',len(group))
 for kind in ['vac','half','first','inv']:
  err=np.array([float(r[kind+'err']) for r in group])
  ratios=np.array([float(r[kind+'rms'])/float(r['vacrms']) for r in group])
  phase=np.array([float(r[kind+'phase'])/float(r['vacphase']) for r in group])
  print(kind,'bias rms delay',err.mean(),np.sqrt(np.mean(err**2)),'field min max',ratios.min(),ratios.max(),'phase min max',phase.min(),phase.max())
 for r in group:
  print(r['name'],'actual/predicted',float(r['delay'])/float(r['first']),'first/half waveform rms',float(r['firstrms'])/float(r['halfrms']),'first/half phase rms',float(r['firstphase'])/float(r['halfphase']),'peak energy err',max(float(r['Eerr']),float(r['Eerr_ref'])))
 print('max prefront diff',max(float(r['pre'])for r in group))
