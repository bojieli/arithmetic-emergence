"""Chain round393/refine/build.py's spacing rescaling onto probe<r>.cu, giving refprobe<r>.cu: the same model on a
FIXED physical box of 540 with spacing h = 540/N.  The fifth-step gradient gets 1/h^2, the mass operator is a mass
term and is not rescaled, time is physical.  Phi's arguments A, D, rc stay in SITE units, because
Phi = -A_phys/r_phys = -(A_phys/h)/r_site, so matching physics between two N means scaling A, D and rc by N/540.
At N = 540 this file produces a program identical to probe<r>.cu (inv = 1, h = 1), which is why the V1 bit-for-bit
gate covers it too.
"""
from pathlib import Path
import sys

r = sys.argv[1]
s = Path('probe%s.cu' % r).read_text()


def edit(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)


edit('double rr=sqrt(double(dx*dx+dy*dy+dw*dw))', 'double h=540./N,rr=h*sqrt(double(dx*dx+dy*dy+dw*dw))')
edit('double ang=dw*K', 'double ang=(dw*h)*K')
edit('return {grad,sum};', 'T inv=T(N/540.);return {grad*inv*inv,sum*inv*inv};')
edit('rad=sqrtf(float(dx*dx+dy*dy+dw*dw))', 'rad=sqrtf(float(dx*dx+dy*dy+dw*dw))*T(540./N)')
edit('N,N/2-16,width', 'N,254,width')
edit('int(round(center))', 'int(round(center/(540./N)))')
edit('  int dx=x-N/2,dy=y-N/2,dw=w-N/2;', '  double spacing=540./N,dx=(x-N/2)*spacing,dy=(y-N/2)*spacing,dw=(w-N/2)*spacing;')
edit('1-abs(delta)', '1-abs(delta)/spacing')
edit('int side=4*R+3', 'int side=2*int(ceil(2*R/(540./N)))+3')
Path('refprobe%s.cu' % r).write_text(s)
print('wrote refprobe%s.cu' % r)
