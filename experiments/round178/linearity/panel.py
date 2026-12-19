import run
run.jobs=sorted([v for v in run.jobs if v[0]in ['full5','full2','challenge/h0','challenge/h5']or v[0].startswith('offset')],key=lambda x:x[0]!='full5')
for m in [10,9,11]:
 run.jobs.append(('synth'+str(m),[0,0,0,m,.032,0,0,0,0],8.8,0))
run.run('higher')
