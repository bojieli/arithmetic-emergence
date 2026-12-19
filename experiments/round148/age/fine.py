s=open('run.py').read()
s=s[:s.index('jobs=')]+"""jobs=[('highcut',48,120,.4,.9,0),('highbox',72,180,.4,.9,0)]
"""+s[s.index('with tempfile'):].replace('[(24,120),(36,120),(36,180)]','[(48,120),(72,180)]')
exec(s)
