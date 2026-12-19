"""Summary figures for the concept review."""
from guide import begin,end,text,line,dot,I,R,T,G,study
def status(name,title,rows):
    begin(title,128+len(rows)*62)
    for i,(l,s,r) in enumerate(rows):
        y=118+62*i
        line(40,y-38,1160,y-38)
        text(40,y,l,I,24,700);text(302,y,s,{'Exact':T,'Conditional':'#365395','Partial':'#925017','Open':R}[s],24,700)
        text(495,y,r,G,23)
    end(name)
status('algebra','Arithmetic and topology in the model',[
('Integers','Exact','Repeated moves count modulo a period.'),
('Addition','Exact','Successive shifts add their counts.'),
('Multiplication','Exact','A rectangle shifts the counter by its signed area.'),
('Prime factors','Partial','Return periods reveal divisibility.'),
('Topology','Conditional','Recovery depends on which states can be probed.')])
status('concepts','What the physical tests establish',[
('Time','Partial','The update supplies a clock tick.'),
('Space','Conditional','Prepared disturbances reveal connections.'),
('Distance','Conditional','Fitting complete signals recovers separations.'),
('Dimension','Partial','The measured value changes with scale.'),
('Energy','Conditional','A revised update conserves a specific energy.'),
('Particles','Partial','A pulse can move while losing internal detail.'),
('Light','Open','The scalar wave lacks photon polarizations.'),
('Relativity','Conditional','Selected clocks agree in an extended model.'),
('Gravity','Open','The original rule keeps the signal front fixed.')])
data=study('round39/readout')
begin('When can a single reading identify a product?',502)
text(40,109,'Correct readings out of 25,000 trials at each noise level',G,26)
for i,r in enumerate([10,9,8,7]):
    y=178+i*72
    text(42,y+5,'10'+['⁻¹⁰','⁻⁹','⁻⁸','⁻⁷'][i],I,26,700)
    n=sum(t['hits'][i] for t in data['coded'][:25])
    line(190,y-3,975,y-3,'#d4e1e3',28)
    line(190,y-3,190+785*n/25000,y-3,T,28)
    text(1010,y+5,f'{n:,}',I,26,700)
text(40,475,'Noise is the standard deviation of the error in the summed field amplitude.',G,23)
end('readout')
import math
rows=study('round44/axial')['runs']
begin('Two clocks in one moving pulse',535)
text(40,102,'Absolute error relative to the predicted rate of relativistic slowing',G,26)
for i,c,name in [(0,T,'Whole pulse'),(1,R,'Internal pattern')]:
    x=656+228*i
    dot(x,49,c,8)
    text(x+17,57,name,c,24,700)
def height(val):return 165+132*math.log10(.5/val)
for v0 in [.5,.1,.05,.01,.005]:
    y=height(v0)
    line(152,y,1125,y)
    text(130,y+6,str(v0)+'%',G,22,400,'end')
for j,n in enumerate([1,2,3,4,6]):
    x=185+j*221
    text(x,471,'Original' if n==1 else '1/'+str(n),G,23,700,'middle')
for label,col,dy in [('carrier',T,26),('tag',R,-14)]:
    old=None
    for j,n in enumerate([1,2,3,4,6]):
        r=next(t['energy'] for t in rows if t['case'][1]==.4 and t['case'][-1]==n)
        val=100*abs(r[label]['ratio']/r['proper_rate']-1)
        x=185+j*221;y=height(val)
        if old:line(*old,x,y,col,3)
        dot(x,y,col,7)
        text(x,y+dy,f'{val:.4f}%',col,20,700,'middle')
        old=x,y
text(40,516,'Horizontal labels show the fraction of the original W spacing and time step. Vertical scale is logarithmic.',G,22)
end('clocklimit')
t=study('round42/carrier')
begin('Can a moving pulse carry an internal pattern?',515)
text(40,105,'Fraction of the pattern remaining within five sites of the pulse after 150 ticks',G,25)
for j,(tag,ids) in enumerate([('Rectangle multiplication',(10,14)),('Commuting moves',(8,12))]):
    text(40,173+155*j,tag,I,25,700)
    for i,a in enumerate(ids):
        z=t[a]['trace'][-1]
        assert z['axis']==2*i and z['twist']==1-j and z['eps']==.01 and z['tick']==150
        val=100*z['core'];y=216+j*155+i*49
        text(42,y+5,['Along X','Along W'][i],G,24)
        line(204,y-3,997,y-3,'#d4e1e3',24)
        line(204,y-3,204+7.93*val,y-3,[R,T][i],24)
        text(1020,y+5,f'{val:.2f}%',I,25,700)
text(40,487,'X changes the shift accumulated by Y. W leaves the counter untouched.',G,23)
end('transport')
