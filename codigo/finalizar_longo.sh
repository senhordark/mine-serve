#!/bin/bash
# uso: finalizar_longo.sh <pasta> <durs csv> <saida.mp4>   (qualquer número de cenas)
set -e
D=$1; DURS=$2; OUT=$3
cd $D
mkdir -p out
sed -e "s/^durs = .*/durs = [$DURS]/" -e "s/^bar = T \/ 8/NB = max(8, round(T \/ 6)); bar = T \/ NB/" -e "s/^for b in range(8):/for b in range(NB):/" /home/claude/reels/codigo/audio.py > audio_local.py
python3 audio_local.py
N=$(echo $DURS | tr ',' '\n' | wc -l)
: > scenes.txt; for i in $(seq 0 $((N-1))); do echo "file 'outc/s$i.mp4'" >> scenes.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i scenes.txt -c copy video.mp4
ffmpeg -y -loglevel error -i video.mp4 -i narr.wav -i out/music.wav -filter_complex \
 "[1:a]volume=2.2,asplit=2[v][key];[2:a]volume=0.35[m];[m][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
