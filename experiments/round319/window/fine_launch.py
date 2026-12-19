from fine_acquire import *
import time
assert time.time()<1797217980
with open('fine.txt','x') as out:
    subprocess.run(cmd(),input=Path('inputs.txt').read_text(),text=True,stdout=out,check=True)
