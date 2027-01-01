v=$1; N=(x powerman-1-te-prefaci-ca-dormi powerman-2-oboseala powerman-3-revizia); O=/home/user/respival/powerman/video/${N[$v]}.mp4; mkdir -p /home/user/respival/powerman/video
ls p${v}_*.mp4 | sed "s/.*/file '&'/" > l$v.txt
ffmpeg -v error -y -f concat -safe 0 -i l$v.txt -i mix$v.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 22 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af "volume=1dB,alimiter=limit=0.8:level=false" -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O
echo $v $(ffprobe -v error -show_entries stream=nb_frames,duration:format=size -of csv=p=0 $O) $(ffmpeg -hide_banner -i $O -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2) max-gol $(ffmpeg -hide_banner -i wav/u$v.wav -af silencedetect=n=-38dB:d=0.3 -f null - 2>&1 | grep -o "duration: .*" | sort -k2 -n | tail -1)
ffmpeg -v error -y -i $O -vf "fps=1/2,scale=150:-1,tile=10x3" -frames:v 1 Z$v.jpg
