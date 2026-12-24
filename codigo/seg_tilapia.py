import subprocess
END=70.034
segs=[(0.0,10.49),(10.93,18.10),(18.57,27.07),(27.45,36.07),(36.50,44.95),(45.30,54.03),(54.34,63.36),(63.70,END)]
durs=[]
for i,(a,b) in enumerate(segs):
    a=max(0,a-0.05); b=min(END,b+0.1); post=1.6 if i==7 else 0.9
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","narr_full.mp3","-af",f"atrim={a}:{b},asetpts=PTS-STARTPTS,adelay=350:all=1,apad=pad_dur={post}","-ar","44100","-ac","2",f"p{i}.wav"],check=True)
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"p{i}.wav"]))
    durs.append(round(d,3))
open("list.txt","w").write("".join(f"file 'p{i}.wav'\n" for i in range(8)))
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-i","list.txt","-c","copy","narr.wav"],check=True)
print(",".join(map(str,durs)), sum(durs))
