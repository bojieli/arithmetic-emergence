from pathlib import Path
import json
cases=[]
for k in (572,579,590):
 for p in json.loads(Path(f'../../round{k}/compact/sealed.json').read_text())['cases']:
    cases.append(dict({'distance':290},**p))
Path('archive.json').write_text(json.dumps(dict(cases=cases)))
