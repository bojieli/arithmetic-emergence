from pathlib import Path
s=Path('lag.py').read_text().replace("[11,21,41]","[21]").replace("for j in range(2):","""f=Path(f'query/{family}_motion_{case}_900_{h}_{dt}.npz')
 if not f.exists():continue
 dc=np.load(f)['phase']
 for j in range(2):""")
s=s.replace("   rms=lambda","""   exact=delta(dc[j]-np.interp(tau,np.arange(901),q))
   rms=lambda""").replace("usable=r['usable']","usable=r['usable'],direct=max(abs(exact)),err=max(abs(exact-new)),rawerr=max(abs(exact-old)),directrms=rms(exact),discrms=rms(exact-new)")
s=s.replace("'oldrms','newrms','maxdx'","'direct','err','rawerr','directrms','discrms'").replace("open('lag.csv'","open('query.csv'")
exec(s)
