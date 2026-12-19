import json
D={k:json.load(open(k+'.json')) for k in ['coarse','weaker','wide','middle','wider']}
for a,b in [('coarse','weaker'),('coarse','wide'),('middle','wider'),('middle','coarse')]:
 print(a,b,*[D[a]['16/10']['response'][q]/D[b]['16/10']['response'][q] for q in ('theta','offset')])
x=D['middle']['16/10'];print('middle',x)
for field in ('theta','offset'):
 v=x['response'][field]
 wave=json.load(open('weak.json'))['wave.2.dat']['10']['response'][field]
 ray=float(open('optical.txt').readlines()[-1].split()[1+(field=='offset')])
 print(field,'ray error',abs(ray/v-1),'wave error',abs(wave/v-1),'max null',max(abs(v['16/10']['off'][field]) for v in D.values()))
 print('reversal',1+D['coarse']['16/10']['response'][field]/D['coarse']['-16/10']['response'][field])
 print('max Y ratio',max(abs(v['16/10']['response']['Y'+field]/v['16/10']['response'][field]) for v in D.values()))
