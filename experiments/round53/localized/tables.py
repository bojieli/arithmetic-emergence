"""Summarize matched grid, period and finite-time diagnostics."""
from pathlib import Path
import json,math
from launch import suite
out=json.load(open('results.json'));dirs=['W','X','Diagonal']
lines=['# Complete localization summaries','', 'Profiles include times 60, 72, 84, 96, 108 and 120. Width ratio divides transverse RMS by launch transverse RMS. Overlap compares normalized radial histograms with launch. The edge column bounds the weight observed in the centered boundary layer at these sample times. Each row reports the least favorable sample separately for each quantity.','', '| Grid | Direction | Weight | Speed | Initial R90 | Max R90 | Max transverse R90 | Max width ratio | Min overlap | Max edge | Min core | Pass |','|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|']
summary={}
for stage,(m,h,H) in suite.items():
    if stage not in out:continue
    rows=out[stage]
    summary[stage]=dict(m=m,h=h,H=H,sites=5*m*m*h,site_updates_per_direction=2*5*m*m*h*round(600/H),velocity=[r['speed'] for r in rows],
        normalized_speed_error=[(.35-r['speed'])/(H*H) for r in rows],direction_spread=max(r['speed'] for r in rows)-min(r['speed'] for r in rows))
    for a in rows:
        for key in ('energy','contrast'):
            q=a[key]
            vals=[stage,dirs[a['d']],key,f"{a['speed']:.6f}"]+[f"{q[k]:.6g}" for k in ('initial_r90','maximum_r90','maximum_transverse_r90','maximum_transverse_ratio','min_overlap','max_edge','min_core')]+[a['passed']]
            lines.append('| '+' | '.join(map(str,vals))+' |')
lines.extend(['','## Matched differences','','All eleven sample times and all three directions enter each maximum. Differences in the first three comparisons vary physical periods at fixed spacing. The subsequent comparisons vary spacing and time step with periods held fixed.','', '| Pair | Weight | Center | Spherical R90 | Transverse R90 | Core fraction | Transverse RMS |','|---|---|---:|---:|---:|---:|---:|'])
for name,z in out['differences'].items():
    for key in ('energy','contrast'):
        vals=[name,key,f"{max(a['center'] for a in z):.6g}"]+[f"{max(a[key][k] for a in z):.6g}" for k in ('sphere_r90','cylinder_r90','core','transverse_rms')]
        lines.append('| '+' | '.join(vals)+' |')
Path('tables.md').write_text('\n'.join(lines)+'\n')
Path('suite.json').write_text(json.dumps(summary,indent=2)+'\n')
