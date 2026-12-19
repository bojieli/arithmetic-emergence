"""Render the article's claim summary using the shared diagram primitives."""
import draw as g
from draw import text,box,line,N,R,T,BG,gray,rule,soft,sand
g.start(1110,'What the model establishes','These results use different versions of the model.')
def heading(y,label,col):
    box(44,y-31,980,y+31,soft if col==T else sand if col==R else '#e4eaec',12)
    text(66,y,label,37,col,'bold','lm')
def item(y,label,a,b):
    text(50,y,label,36,N,'bold','lm')
    text(286,y,a,33,N,'normal','lm')
    text(286,y+43,b,33,N,'normal','lm')
heading(219,'Derived under stated assumptions',T)
item(293,'Arithmetic','Under regular symmetry, wave responses','can identify the 125- or 625-state group.')
line(48,381,976,381)
item(424,'Speed','One fixed pattern of spatial links gives','a limiting wave speed of 0.71277.')
heading(557,'Measured in simulations',N)
item(631,'Matter','One core kept 78% of its early energy','after 100 million simulated time units.')
line(48,719,976,719)
item(762,'Clocks','After a shift in starting location, two of','three clocks missed a 2 ppm tolerance.')
heading(895,'Unresolved',R)
text(56,970,'Can one model with evolving spatial links sustain',37,N,'normal','lm')
text(56,1022,'matter, a shared speed limit and clocks that agree?',37,N,'normal','lm')
g.save('evidence')
