from solve import *
x=np.load('drive.npz')
v=x['v'][cen-205]
t=np.arange(0,2185,.25)
b,h=pulse(v,t)
assert np.max(abs(x['b'][:2185]-b[::4]))<1e-9
assert np.max(abs(x['h'][:2185]-h[::4]))<1e-9
print('peak primitive, max gradient, norm², support, active samples within .001',abs(h).max(),abs(np.gradient(b,.25)).max(),np.sum(b*b)*.25,t[abs(b)>1e-10][[0,-1]],sum(abs(b)>.999))
a=abs(np.fft.rfft(b))**2;freq=np.fft.rfftfreq(len(b),.25)
print('frequencies below which 99%,99.99%,99.9999% power',freq[np.searchsorted(a.cumsum()/a.sum(),[.99,.9999,.999999])])
fig=['<svg xmlns="http://www.w3.org/2000/svg" width="860" height="330" viewBox="0 0 860 330"><rect width="860" height="330" fill="white"/><g font-family="system-ui,sans-serif" font-size="12" fill="#213049">']
fig+=['<text x="56" y="28" font-size="18" font-weight="bold">One common incoming pulse</text>', '<text x="56" y="51">Center field divided by peak magnitude</text>','<rect fill="#e6e8fb" x="790" width="28" y="67" height="212"/>','<text x="805" y="53" text-anchor="end">Age window</text>']
for z in range(-1,2):
 y=172-z*100
 fig.append(f'<path d="M56 {y}H826" stroke="#bfd1d8"/><text x="42" y="{y+4}" text-anchor="end">{z}</text>')
for j in range(0,2200,250):
 u=56+j*.35
 fig.append(f'<text x="{u}" y="300" text-anchor="middle">{j}</text>')
xy=' '.join(f'{56+.35*j:.2f},{172-100*k:.2f}' for j,k in zip(t[::2],b[::2]))
fig.append(f'<polyline points="{xy}" stroke="#007477" stroke-width="1.6" fill="none"/><text x="430" y="321" text-anchor="middle">Simulation time</text></g></svg>')
Path('wave.svg').write_text(''.join(fig))
