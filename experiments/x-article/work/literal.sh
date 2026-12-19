set -e
dest="$PWD"
cd "$(mktemp -d)"
claude --safe-mode --tools "" --strict-mcp-config --disable-slash-commands --no-session-persistence --model claude-fable-5-2 --output-format json -p "$(cat "$dest/$1.prompt")" < "$dest/baseline.md" > "$dest/$1.json"
python3 - "$dest/$1" <<'PY'
import json,sys
f=sys.argv[1];r=json.load(open(f+'.json'));print(f,r.get('modelUsage',{}).keys(),r['is_error'],len(r['result']));open(f+'.txt','w').write(r['result'])
PY
