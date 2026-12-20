"""Draw the same three modular counters at two different steps."""
import math
from PIL import ImageFont
import canvas as c

for zh in (False, True):
    if zh:
        c.HERE = c.VIS.parent / 'zh'
        c.g.font = lambda size, bold: ImageFont.truetype(
            '/System/Library/Fonts/Hiragino Sans GB.ttc', int(size*c.g.S), index=2 if bold else 0)
    c.start(None, '算术' if zh else 'Arithmetic',
            '第 7 步和第 19 步，表盘读数完全相同' if zh else 'The same readings at steps 7 and 19',
            '三根指针都从 0 出发，每一步各顺时针走一格。' if zh else 'All three hands start at zero and advance one position clockwise per step.')
    for step, y in [(7, 284), (19, 580)]:
        c.label(164, y, f'第 {step} 步' if zh else f'Step {step}', c.W, 44, 'mm')
        for n, x in zip([2, 3, 4], [465, 825, 1185]):
            c.circle(x, y, 115, '#10213b', c.D, 3)
            for i in range(n):
                theta = math.tau*i/n
                dx, dy = math.sin(theta), -math.cos(theta)
                selected = i == step % n
                c.label(x+86*dx, y+86*dy, str(i), c.C if selected else c.M, 43 if selected else 34, 'mm')
                if selected:
                    c.arrow(x, y, x+57*dx, y+57*dy, c.C, 8, 17)
            c.circle(x, y, 9, c.C)
    c.label(164, 432, '再走 12 步' if zh else '12 more steps', c.A, 34, 'mm')
    for n, x in zip([2, 3, 4], [465, 825, 1185]):
        c.label(x, 432, f'转了 {12//n} 圈' if zh else f'{12//n} full turns', c.A, 34, 'mm')
    c.save('dials')
