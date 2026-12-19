from born import *
src=Path('born.py').read_text()
src=src[:src.index(" k=round")].replace("def born(r):","def trace(r):")+" return z\n"
exec(src)
for r in [969,990,985,1014]:
    if r==1014 and Path('1014minus.dat').stat().st_size!=9373000: continue
    z=trace(r)
    a,b=get(r)
    raw=.5*(a[:,5]-b[:,5]).mean(1)
    print(r,'lo hi predicted, measured, diff')
    for lo,hi in [(200,400),(400,480),(480,580),(580,680),(480,680),(480,720),(0,720)]:
        win=np.arange(lo,hi+1)
        fit=lambda y:np.polyfit(win,age(y)[win],1)[0]*1e6
        print(lo,hi,*np.round([fit(z),fit(raw),fit(raw-z)],6))
    rms=lambda y:np.sqrt(np.mean(y*y))
    print('relative waveform RMS error full and late',rms(z-raw)/rms(raw),rms(z[period]-raw[period])/rms(raw[period]))
