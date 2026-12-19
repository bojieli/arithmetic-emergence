import math
for v in [0,.1,.3,.5,.8,.95]:
    gamma=1/math.sqrt(1-v*v)
    # both identical mass-one waves, transfer perpendicular to velocities
    E=gamma
    p=E*v
    J=1+2*p*p
    gpar=2*(E*E-p*p)**2-1
    ganti=2*(E*E+p*p)**2-1
    grest=2*E*E-1
    assert abs(grest-J)<1.e-12 and abs(gpar-1)<1.e-12
    print(v,J,J**2/gpar,J**2/ganti,J/grest)
