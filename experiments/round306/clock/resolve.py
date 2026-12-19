from shared import *
for src,dst in [('blind209.28fdo4eC','d6L36boostp200g32'),('blind209.xjGyHCcz','d6L36shiftp350g32')]:
    # The remote source timestamps are 10:43:25 and 10:43:06 UTC+8.
    # Compare to the two separate launch logs and the saved configuration.
    cfg=json.loads((base/(dst+'.json')).read_text())
    rb=base/(src+'.aperture.bin')
    text=base/(src+'.records.txt')
    assert len(text.read_text().splitlines())==451 and (base/(dst+'.part')).stat().st_size==0
    assert not (base/(dst+'.txt')).exists()
    text.rename(base/(dst+'.txt'))
    print(dst,origin(cfg,str(base/dst),data.decode_file(rb,cfg['h'])))
    rb.rename(base/(dst+'.bin'))
    (base/(dst+'.part')).rename(base/(dst+'.transport-failed'))
