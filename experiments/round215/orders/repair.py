from pathlib import Path
s=Path(__file__).with_name('infer.py').read_text()
a=s.index(' origin=f[0]');b=s.index(' T=[[]')
s=s[:a]+' basis={}\n for origin in sorted(Q):\n  if origin in basis:continue\n'+''.join(' '+line.replace('origin=f[0];frame','frame').replace('basis={origin:frame}','basis[origin]=frame') for line in s[a:b].splitlines(True))+s[b:]
s=s.replace("  Z[i]={u for u,n in cnt.items() if n==4}", """  Z[i]={u for u,n in cnt.items() if n==8} or {u for u,n in cnt.items() if n==4}
  if len(Z[i])>2:
   six={u:sum(cnt[b] for a in H[u] for b in H[a])for u in Z[i]}
   Z[i]={u for u in six if six[u]==max(six.values())}""").replace('len(s)!=2','len(s) not in (1,2)')
exec(s)
