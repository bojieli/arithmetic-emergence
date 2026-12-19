from pathlib import Path
s=Path('../../round1221/memory/score.py').read_text().replace('sine','abelian').replace('name(h,a,1,0)','name(h,a,1,abelian)')
s=s.replace('  age=PchipInterpolator','''  if np.min(np.diff(p))<=0:
   print('Abstain on nonmonotone calibration',h,a,r,abelian,o,np.min(np.diff(p)))
   break
  age=PchipInterpolator''')
s=s.replace(' for start in [200,0]:',' if len(ages)<2:continue\n for start in [200,0]:')
s=s.replace("  rows.append(rec);",'''  rec.update(min1=min(abs(e)),min2=min(abs(f)),endpoint=int(max(abs(u[960]-tau[960]) for u in ages)<=.05),posok=int(abs(z[960,16]-pred*np.sqrt(.95))<=.25),locok=int(min(z[w,17])>.5),miss=max(z[:,20]),meanerr=max(abs(z[:,14]-z[:,15])),ret240=z[960,17],min_neutral_removed=min(z[:,18]/z[0,18]),loc240=z[960,9],maxPostVel=max(abs(np.diff(z[800:,16])))*4/np.sqrt(.95))
  rows.append(rec);''')
s=s.replace('if len(rows)==32:', 'if rows:')
Path('score.py').write_text(s)
