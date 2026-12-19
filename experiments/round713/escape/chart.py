from compare import *
s=['<svg xmlns="http://www.w3.org/2000/svg" width="970" height="556" viewBox="0 0 970 556" style="font-family:system-ui,sans-serif;fill:#152332"><rect width="100%" height="100%" fill="#fafbfd"/>']
def text(x,y,t,size=15,anchor="start",weight=450):
    s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}">{t}</text>')
def rect(x,y,w,h,c):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
text(28,37,'Energy crossing the absorber onset',24,weight=700)
text(28,65,'Native radial runs · integrated outward energy from t = 0.25M to 1.25M · common scale')
cols=['#738699','#00645e','#d98123']
for i,(x,t) in enumerate(zip([28,182,529],['Carrier band','Second harmonic above threshold','Second harmonic below threshold'])):
    rect(x,86,15,15,cols[i]);text(x+22,99,t,14)
for j,(tag,title) in enumerate(zip(['npair','nsel'],['Adjacent pair','Selected orientation'])):
    left=100+465*j; top=191;scale=359
    text(left,146,title,19,weight=650)
    for t in [0,.25,.5,.75,1]:
        x=left+scale*t
        rect(x,top-10,1,284,'#d2d8df');text(x,top+299,f'{t:g}',13,'middle')
    for i,on in enumerate((400,1200,2400,3200)):
        e,f=get(tag,on)
        a=f[(f[:,0]>=250000)&(f[:,1]<=1250000)&(f[:,2]==on)&(f[:,3]==0)]
        b=a[a[:,4]==0].sum(0)*1e5
        m=a[a[:,4]==1].sum(0)*1e5
        y=top+71*i
        text(left-10,y+22,f'r {on}',14,'end')
        x=left
        for value,c in zip((m[7],b[8],b[9]),cols):
            rect(x,y,value*scale,31,c);x+=value*scale
        text(x+6,y+22,'%.3f'%b[6],14,weight=600)
text(28,533,'Labels show total flux in all fields. Bars omit small residual channels. Each radius uses its own simulation.',14)
Path('escape.svg').write_text(''.join(s)+'</svg>')
