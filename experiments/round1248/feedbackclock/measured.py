from pathlib import Path
s=Path('score.py').read_text().replace('  errors=[]','''  from scipy.integrate import cumulative_trapezoid
  clock=lambda ar:cumulative_trapezoid(1+ar['mean'],ar['t'],initial=0)
  measured=PchipInterpolator(clock(ref),ref['t'],extrapolate=False)(clock(a))
  assert np.isfinite(measured).all()
  errors=[]''').replace('errors.append(age-T)','errors.append(age-measured)').replace("'scores.csv'","'measured.csv'")
exec(s)
