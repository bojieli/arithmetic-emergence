from pathlib import Path
exec(Path('exchange.py').read_text().split('x=vel(80)')[0])
print('u, tensor, retained residue, required correction')
for u in [.9,.99,.999,.9999,.99999]:
    z=np.array([1.,0.,0.,0.,0.,0.])
    a=stress(u,z)
    J=np.trace(a)
    s=1-u*u
    tensor=s*direct(u,a,a)
    print(u,tensor,J*J,tensor-J*J)
    assert abs(tensor-s*s)<1e-8
    assert abs(tensor-J*J+4*u*u)<1e-8
