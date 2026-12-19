from pathlib import Path
s=Path('polelaunch.py').read_text()
pos=s.index("exec('''def predict")
exec(s[:pos])
s=s.replace('k=np.where', 'a=2*a/(1+np.sqrt(1+h*h*a/3))\n  k=np.where')
s=s.replace('  diag[-d:]-=np.exp(2j*np.arcsin(h*k/2))/h**2','''  g=np.exp(2j*np.arcsin(h*k/2))/h**2
  diag[-d:]-=g+h*h/12*(4/h**2*g-g*g)
  extra=sp.diags(np.r_[np.zeros((L-2)*d),g/12],offsets=d,shape=G.shape)
''').replace('G+sp.diags(diag)','G+sp.diags(diag)+extra+extra.T')
exec(compile(Path('polelaunch.py').read_text()[pos:],'launch4','exec'))
