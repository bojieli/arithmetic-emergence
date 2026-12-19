set -eu
for spec in cloudml3:native:mixed cloudml4:native:pure cloudml4:alt:pure cloudml5:alt:mixed;do
 h=${spec%%:*};rest=${spec#*:};law=${rest%:*};profile=${rest#*:}
 f=${profile}_rest_0.0_1000_1.0_0.025_70.npz
 dir=/public-tools/r599/$law
 if test ! -s "$law/$f" && mier-connect ssh "$h" -- "test -s $dir/$f";then scp -O "$h:$dir/$f" "$law/$f.part";mv "$law/$f.part" "$law/$f";fi
done
