B=https://images.segmind.com/generations/288ae3cf-f8ab-4923-a426-f05ea3f3d3f2
while read n i; do [ -s cl/$n.mp4 ] || echo "$n $i"; done < vid.txt | xargs -P12 -r -n2 sh -c "curl -sf $B/\$1.mp4 -o cl/\$0.mp4 || echo lipsa \$0"
