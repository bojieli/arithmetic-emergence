from pathlib import Path
s=Path('form.py').read_text()
needle="    E25 = cp.fft.ifftn(cp.fft.fftn(O[0]) * TH[25]).real"
assert s.count(needle)==1
Path('core.py').write_text(s.replace(needle,'''    ek = cp.fft.fftn(O[0])
    mid=(N//2,)*3
    for radius in (15,40,25):
        field=cp.fft.ifftn(ek*TH[radius]).real
        r['Ec'+str(radius)]=float(field[mid])
        r['Em'+str(radius)]=float(field.max())
    E25=field
    r['imax25']=[int(i) for i in np.unravel_index(int(E25.argmax()),E25.shape)]
    del ek'''))
