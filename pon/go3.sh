cd /home/claude/pon; for n in $@; do rm -f scenes/e${n}_*; done; rm -f render$1.log
python3 - $@ <<'P' > jobs$1.txt
import render,sys
for n in map(int,sys.argv[1:]):
    N=int(render.setup(n)[2]*30)
    for a in range(0,N,480):print("JOB",n,a,a+480)
P
sed -n "s/^JOB //p" jobs$1.txt | xargs -P 2 -L 1 python3 render.py > render$1.log 2>&1
if grep -q Traceback render$1.log || ls scenes/*.tmp.mp4 2>/dev/null; then echo RENDER FAILED; exit 1; fi
enc(){ n=$1; ls $PWD/scenes/e${n}_*.mp4 | sed "s/.*/file '&'/" > l$n.txt; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/mix$n.wav); b=$(python3 -c "print(min(4500000,int(27.5e6*8/$D-200000)))")
g=$(ffmpeg -v info -i out/mix$n.wav -af loudnorm=print_format=summary -f null - 2>&1 | awk '/Input Integrated/{print -14.4-$3}')
X="-c:v libx264 -preset medium -b:v $b -maxrate $((b*2)) -bufsize $((b*4)) -pix_fmt yuv420p -threads 1 -passlogfile out/p$n"
ffmpeg -v error -y -f concat -safe 0 -i l$n.txt -an $X -pass 1 -f null - && ffmpeg -v error -y -f concat -safe 0 -i l$n.txt -i out/mix$n.wav -map 0:v -map 1:a $X -pass 2 -af "volume=${g}dB,lowpass=f=14500,alimiter=limit=0.76:level=0:attack=2:release=60" -c:a aac -b:a 192k -shortest -movflags +faststart out/pon-$n.tmp.mp4 && mv out/pon-$n.tmp.mp4 out/pon-$n.mp4; }
for n in $@; do enc $n & done; wait; echo done >> render$1.log
