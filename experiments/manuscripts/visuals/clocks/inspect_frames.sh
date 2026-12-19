set -eu
cd "$(dirname "$0")"
for name in order-time dilation return; do
  ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of default=nw=1 "$name.gif"
  ffmpeg -v error -y -i "$name.gif" -vf "select='eq(n,0)+eq(n,35)+eq(n,57)+eq(n,105)',scale=500:-1,tile=2x2" -frames:v 1 "check-$name.png"
done
