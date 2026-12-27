#!/bin/bash
# usage: banc_fix.sh out_dir porte_path
out=$1; p=$2; mkdir -p $out
for f in /tmp/dgchk/_carnet_hark/1-vivant/dg-v4/outils/fixtures/*.html; do
  n=$(basename $f .html); cp $f /tmp/fx_$n.html
  s=$(date +%s%N); python3 $p /tmp/fx_$n.html --mode site --v18 /tmp/v18z/scripts --reset > $out/$n.txt 2>&1; c=$?; e=$(date +%s%N)
  echo "$n $c $(( (e-s)/1000000 ))" >> $out/codes.txt; rm -f /tmp/.porte-fx_$n.json
done
