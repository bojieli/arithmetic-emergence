from normalize import *
from radiative import matrix as raw
for q in sys.argv[1:]:
    a=raw(q);b=matrix(q)
    for s in [.0005,.00025,.000125,.0000625,.00003125,.000015625,.0000078125]:
        A=a(1j*s)[:2].real;B=b(1j*s)[:2].real
        print(q,s,*A,*B,*(B/s**2),flush=True)
