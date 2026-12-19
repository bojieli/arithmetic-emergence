from pathlib import Path
p=Path('replay.sh')
s=p.read_text().replace('sha256sum -c freeze.sha256','sha256sum -c freeze.sha256').replace(' "$py" buildextra.py',' "$py" buildextra.py\n "$py" buildlag.py').replace(' in drive common dense;', ' in drive common dense lag;').replace(' "$py" common.py full >common.log',' "$py" common.py full >common.log\n "$py" lag.py full >lag.log')
if 'lag_replay' not in s:s+='"$py" lag.py >lag_replay.log\n'
if 'buildlag.py' not in p.read_text():p.write_text(s)
