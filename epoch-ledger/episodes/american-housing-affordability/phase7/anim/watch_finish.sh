#!/usr/bin/env bash
# Detached: finish each test (join, mux, QC) as soon as all its chunks exist.
HERE=$(cd "$(dirname "$0")" && pwd); P=/home/user/OpenMontage/projects/american-housing-affordability/phase7
todo="T1:0:1428 T5:28176:29108 T4:19725:20514 T7:5100:6092 T2:10495:11111 T3:14133:15823"
while [ -n "$todo" ]; do left=""
  for j in $todo; do IFS=: read T F0 F1 <<< "$j"; ok=1
    for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); [ -s "$(printf "%s/renders/%s/c_%05d_%05d.mp4" "$P" $T $a $b)" ] || { ok=0; break; }; done
    if [ $ok = 1 ]; then echo "$(date +%T) finishing $T"; "$HERE/finish.sh" $T $F0 $F1 || echo "$(date +%T) FINISH FAILED $T"; else left="$left $j"; fi
  done; todo=$(echo $left); [ -n "$todo" ] && sleep 60; done
echo "$(date +%T) all finished"
