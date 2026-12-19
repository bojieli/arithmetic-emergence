from pathlib import Path
import math
x=Path('first.cu').read_text()
x=x.replace('(i%5==1||i%5==4)?.483223994571686:.1348099941782089',str((math.sqrt(5)-1)/4))
x=x.replace('1.0335520108566278',str((5-math.sqrt(5))/2))
for name in ['i','j','r']:
 x=x.replace(f'TAU*{name}/5',f'2*TAU*{name}/5')
Path('clock.cu').write_text(x)
