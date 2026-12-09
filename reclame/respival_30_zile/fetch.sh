# fetch.sh key id0 id1 ... : download per-segment wavs, trim edge silence, log ids
k=$1; shift; i=0; G=https://images.segmind.com/generations/288ae3cf-f8ab-4923-a426-f05ea3f3d3f2
for id in "$@"; do
  for t in 1 2 3 4 5 6 7 8 9 10; do curl -sf -o vo/tmp_$id.wav $G/$id.wav && break; sleep 6; done
  ffmpeg -v error -y -i vo/tmp_$id.wav -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" vo/${k}_$i.wav && rm vo/tmp_$id.wav
  printf "%s_%s\t%s\n" $k $i $id >> ids.tsv; printf "%s %.2f\n" $i $(ffprobe -v error -show_entries format=duration -of csv=p=0 vo/${k}_$i.wav); i=$((i+1))
done
