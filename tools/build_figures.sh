#!/bin/sh
# Biên dịch hình (cần TeX Live có XeLaTeX, tkz-euclide, tkz-tab) rồi tách thành SVG.
cd "$(dirname "$0")/../build" || exit 1
xelatex -interaction=nonstopmode hinh.tex >/dev/null
n=$(pdfinfo hinh.pdf | awk '/^Pages/{print $2}')
i=1; while [ $i -le $n ]; do pdftocairo -svg -f $i -l $i hinh.pdf ../assets/hinh/h$i.svg; i=$((i+1)); done
echo "$n trang SVG"
echo "Lỗi LaTeX: $(grep -c '^!' hinh.log)"
