from pathlib import Path
s=Path('meas.py').read_text().replace('import numpy','from cal import predict\nimport numpy').replace("'./meas'","'./meas' if style=='cal' else './wide'").replace('0 if validate else .16*v','predict(w,50 if style=="cal" else 90)[2]*v/np.sqrt(1-v*v)')
s=s[:s.index("if __name__")]+'''
w=float(sys.argv[1])
for h,dt,L in [(1,.05,760),(.75,.025,760)]:
    for v,D in [(0,0)]+[(v,D) for v in [.02,.04] for D in [120,0,480,240]]:
        for style in ['cal','wide']:
            start=time.time();run(w,D,v,h,dt,L,720,style=style)
            print(style,w,h,dt,L,v,D,time.time()-start,flush=True)
'''
Path('calrun.py').write_text(s)
Path('wide.cu').write_text(Path('meas.cu').read_text().replace('r-50.','r-90.'))
