from pathlib import Path
import sys
r=sys.argv[1]
s=Path('sym'+r+'.cu').read_text()
def edit(a,b,n=1):
 global s
 assert s.count(a)==n,(a,s.count(a))
 s=s.replace(a,b)
edit('double rr=sqrt(double(dx*dx+dy*dy+dw*dw))','double h=540./N,rr=h*sqrt(double(dx*dx+dy*dy+dw*dw))')
edit('double ang=dw*K','double ang=(dw*h)*K')
edit('return {grad,sum};','T inv=T(N/540.);return {grad*inv*inv,sum*inv*inv};')
edit('rad=sqrtf(float(dx*dx+dy*dy+dw*dw))','rad=sqrtf(float(dx*dx+dy*dy+dw*dw))*T(540./N)')
edit('N,N/2-16,width','N,254,width')
edit('int(round(center))','int(round(center/(540./N)))')
edit('  int dx=x-N/2,dy=y-N/2,dw=w-N/2;','  double spacing=540./N,dx=(x-N/2)*spacing,dy=(y-N/2)*spacing,dw=(w-N/2)*spacing;')
edit('1-abs(delta)','1-abs(delta)/spacing')
edit('int side=4*R+3','int side=2*int(ceil(2*R/(540./N)))+3')
Path('refine.cu').write_text(s)
