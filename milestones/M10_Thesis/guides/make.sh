#!/bin/bash
set -eu
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'echo "Build log folder $out"' EXIT
for name in "${@:-reader}"; do
case "$name" in
reader) f=Huong_dan_code_MATLAB_MnAl;;
run) f=Huong_dan_chay_Monte_Carlo;;
qa) f=Cau_hoi_phan_bien_do_an;;
slides) f=Bao_ve_MnAl;;
esac
for pass in 1 2;do
xelatex -interaction=nonstopmode -halt-on-error -output-directory="$out" "$name.tex" > "$out/build" || { tail -25 "$out/build";exit 1; }
done
grep -E 'Missing character|Overfull|Warning:|Output written' "$out/$name.log"|sort|uniq -c|head -20
cp "$out/$name.pdf" "../$f.pdf"
done
