import numpy as np,csv
rows=list(csv.DictReader(open('convergence.csv')))
for w in ('.394591845','.407'):
 for stat in ('peak','centroid'):
    def find(h,dt,k=.04,method='kick',start=0):
        r,=[r for r in rows if float(r['w'])==float(w) and float(r['h'])==h and float(r['dt'])==dt and float(r['vnom'])==k and r['style']==method and int(r['start'])==start and r['method']==stat]
        return float(r['error'])*1e6
    seq=np.array([find(.5,dt) for dt in (.1,.05,.025,.0125)])
    ex=seq[-1]+(seq[-1]-seq[-2])/3
    print(w,stat,'temporal ppm',seq,'ratios',np.diff(seq)[:-1]/np.diff(seq)[1:],'extrapolated',ex)
    print('spatial ppm',[find(h,.025) for h in (1,.75,.5)],'fresh ppm',find(.5,.025,method='fresh'),'late ppm',find(.5,.025,start=15),'0.08ppm',find(.5,.025,k=.08))
