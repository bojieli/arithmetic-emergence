import numpy as np,csv
with open('windows.csv','w') as f:
 out=csv.writer(f)
 out.writerow(['kind','dt','distance','start','end','m1_ppm','m2_ppm','m1_phase_start_urad','m1_phase_end_urad'])
 for kind in ('pair','reverse'):
    for dt in (.05,.1):
        for d in (220,260,300):
            y=[]
            for j in (0,1,2,-2,-1):
                with np.load(f'compact/ab_{d}_{j}_{kind}_2_{dt}_1100_0.npz') as a:
                    rest=a['rest'];y.append(a['phi']-rest)
            amp=np.fft.rfft(y,axis=0)[1:]*4e5
            for start in range(0,901,50):
                g=slice(start,start+201)
                slope=lambda x:np.polyfit(np.arange(201),x[g],1)[0]
                out.writerow([kind,dt,d,start,start+200,*[abs(slope(row)/slope(rest)) for row in amp],abs(amp[0,start]),abs(amp[0,start+200])])
