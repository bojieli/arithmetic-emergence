from pathlib import Path
s=Path('../../round164/even/audit.py').read_text()
s=s.replace('tau/6','tau/7').replace('a%6','a%7').replace('range(6)','range(7)').replace('range(18)','range(21)').replace('%18','%21').replace('%6','%7')
s=s.replace('k*5/6','k*6/7').replace('w+6','w+7').replace('w+5','w+6').replace('k/6','k/7')
s=s.replace('1 if y%3==0 else (math.sqrt(3)-1)/2','[1,.3624352652825158,.14888804105721784,.3115523497122332][min(y%7,7-y%7)]')
s=s.replace('(3-math.sqrt(3))','1.2751294694326845').replace('/6 ','/7 ').replace('/12','/14').replace('((-1)**t)','z(-3*t)')
Path('scalar.py').write_text(s)
