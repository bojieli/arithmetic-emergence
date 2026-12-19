from pathlib import Path
s=Path('run.py').read_text()
s=s.replace("if __name__=='__main__':","J={'single'+str(i):(2,i,8.8,0.,.032)for i in (1,2,4,8)}\nif __name__=='__main__':")
s=s[:s.index('  keys=[')]+'  keys=[]\n'+s[s.index('  for key in keys'):]
exec(s)
