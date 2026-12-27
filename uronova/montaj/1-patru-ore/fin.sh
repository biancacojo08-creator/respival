ls p_*.mp4 | sed "s/.*/file '&'/" > l.txt; O=/home/user/respival/uronova/video/1-patru-ore-test.mp4; mkdir -p ${O%/*}
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 22 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af "volume=1dB,alimiter=limit=0.8:level=false" -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv $O
ffmpeg -hide_banner -i $O -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 &
ffmpeg -v error -y -i $O -vf "fps=1/1.6,scale=168:-1,tile=12x5" -frames:v 1 fin.jpg &
ffmpeg -v error -y -ss 2.2 -t 3 -i $O -vf "crop=560:560:0:1130,fps=6,scale=220:-1,tile=9x2" -frames:v 1 lip.jpg & wait
