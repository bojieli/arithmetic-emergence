"""Check article media, gallery references and upload copies after packaging."""
from pathlib import Path
from zipfile import ZipFile
from PIL import Image
import re
import base64

root = Path(__file__).resolve().parents[2]
source = (root / '04-x-article.md').read_text()
paths = [Path(s) for s in re.findall(r'^!\[.*?\]\((visuals/wide/.*?)\)', source, re.M)]
assert len(paths) == len(set(paths)) == 38
assert sum(p.suffix == '.gif' for p in paths) == 20
article = (root / '04-x-article.html').read_bytes()
gallery = (root / 'gallery.html').read_bytes()
media = {'00-main-findings.png': Path('visuals/wide/main-findings.png'), 'cover.png': Path('cover.png'), '28-findings.png': Path('visuals/wide/findings.png')}
numbers=(root/'visuals/wide/numbers.txt').read_text().split()
for i, p in enumerate(paths, 1):
    i = numbers[i-1]
    media[f'{i}-{p.name}'] = p
    if p.suffix == '.gif':
        media[f'posters/{i}-{p.stem}.png'] = p.with_suffix('.png')

frames = 0
with ZipFile(root / 'x-ready.zip') as z:
    for name, p in media.items():
        data = (root / p).read_bytes()
        assert z.read(name) == data, name
        if name not in ('cover.png', '00-main-findings.png', '28-findings.png'):
            encoded = base64.b64encode(data)
            assert encoded in article and encoded in gallery, name
        with Image.open(root / p) as im:
            assert im.size == ((1920,1080) if name in ('cover.png','00-main-findings.png','28-findings.png') else (1440,810)), name
            if p.suffix == '.gif':
                assert im.n_frames > 1
                frames += im.n_frames
            for index in range(im.n_frames):
                im.seek(index)
                im.load()
                assert im.width * 9 == im.height * 16, name
with Image.open(root / 'visual-index.jpg') as sheet:
    assert sheet.size == (2560,1680)
print(f'Checked {len(paths)} figures, {frames} animation frames, stills, cover, summary and upload copies.')
