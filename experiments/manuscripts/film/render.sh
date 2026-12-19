set -eu
cd "$(dirname "$0")"
work=${FILM_WORK:-/tmp/fieldfilm}
py="$work/.venv/bin/python"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
"$py" film.py 0 1 9 10 13 14 >"$work/core.log" 2>&1 & core=$!
"$py" film.py 2 3 4 6 >"$work/arithmetic.log" 2>&1 & arithmetic=$!
"$py" film.py 5 7 8 11 12 >"$work/physics.log" 2>&1 & physics=$!
wait "$core"; wait "$arithmetic"; wait "$physics"
for i in $(seq 0 14);do printf "file 'v%02d.mp4'\n" "$i";done >"$work/list.txt"
ffmpeg -loglevel error -y -f concat -safe 0 -i "$work/list.txt" -i "$work/audio.wav" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -af 'loudnorm=I=-16:TP=-1.5:LRA=8' -movflags +faststart -metadata title='Could the universe be computational?' film.mp4
