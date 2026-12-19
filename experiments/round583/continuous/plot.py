import numpy as np
M=np.loadtxt('source_sensitivity.txt')
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="420" viewBox="0 0 1040 420"><rect width="1040" height="420" fill="#fcfcf9"/><g font-family="Helvetica Neue,Arial,sans-serif" fill="#223540" font-size="14">']
def label(x,y,s,anchor='middle',size=14):
 out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}">{s}</text>')
def line(x,y,X,Y,col='#ced6dc',w=1):
 out.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{col}" fill="none" stroke-width="{w}"/>')
def dot(x,y,c,D):
 out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>' if D!=270 else f'<rect x="{x-4}" y="{y-4}" width="8" height="8" fill="{c}"/>')
label(275,32,'Distance error and first-order prediction',size=19)
label(775,32,'Distance sensitivity after adjustment',size=19)
label(275,55,'Inferred separation minus true separation')
label(775,55,'Median RMS slope per unit distance (×10⁻⁶)')
out.append('<rect x="70" y="210" width="410" height="120" fill="#faeee6"/>')
for i in range(5):
 y=90+i*60
 label(57,y+5,f'{-.5*i:g}','end')
 line(70,y,480,y)
 label(553,y+5,f'{.4-.1*i:.1f}','end')
 line(565,y,985,y)
colors=['#146374','#44756b','#a76924','#a33d39']
for j,(D,col) in enumerate(zip([260,270,290,300],colors)):
 a=M[M[:,0]==D]
 x0=115+j*107
 label(x0,355,str(D)+' '+('CPU' if D==270 else 'axial'))
 xx=np.linspace(x0-36,x0+36,len(a))
 for i,(x,obs,fit) in enumerate(zip(xx,90-120*a[:,1],90-120*a[:,-2])):
    dot(x,obs,col,D)
    if i:line(xPrev,yPrev,x,fit,col,1.6)
    xPrev,yPrev=x,fit
 for i,v in enumerate(np.median(a[:,[3,4,5,6]],axis=0)):
    x=600+110*i;y=330-600*v
    dot(x,y,col,D)
    if i:line(xPrev,yPrev,x,y,col,2)
    xPrev,yPrev=x,y
 dot(607+j*96,392,col,D)
 label(618+j*96,397,str(D),'start')
for i,t in enumerate(['Fixed','Phases','Full pair','Pair + time']):
 label(600+i*110,355,t)
label(275,393,'Points show cases. Lines show predicted bias.')
out.append('</g></svg>')
open('precision.svg','w').write(''.join(out))
