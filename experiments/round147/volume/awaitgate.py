# This runner belongs to the original timed reservation. Use pipeline.sh for replay.
import time,datetime,subprocess
from pathlib import Path
old=Path('../../round131/packet')
def clear():
    stop=(old/'amplitude.log').exists() and 'insufficient time' in (old/'amplitude.log').read_text()
    return (stop or (old/'p6lowX1.txt').exists()) and not list(old.glob('*.part'))
while not clear():
    if datetime.datetime.now(datetime.timezone.utc)>datetime.datetime(2026,12,13,22,46,tzinfo=datetime.timezone.utc):
        raise SystemExit('handover exceeded window')
    time.sleep(15)
subprocess.run(['bash','pipeline.sh'],check=True)
