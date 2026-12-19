import csv,numpy as np
ref={}
for line in open('frozen.txt'):
 name,start,_,_,shift,_,bias,_,std,*_=line.split()
 f,m,*_=name.split('_')
 ref[f,m,start]=float(shift),float(std)
for row in csv.DictReader(open('../../round592/comparison/scores.csv')):
 f,t,start=row['family'],row['tag'],row['start']
 if row['track']!='peak' or t=='native':continue
 if t not in ['0','1']:continue
 m=['orig','mapped'][int(t)]
 shift,std=ref[f,m,start]
 obs=float(row['restShiftPPM'])
 print(f,m,start,'radial %.5f actual %.5f error %.5f logstd %.7f measured %.7f'%(shift,obs,obs-shift,std,float(row['rest_logAmpStd'])))
