"""Monta a narração do vídeo LONGO.
Uso: python3 montar_longo.py <pasta> <grupos>
  <pasta>/voz/v0.wav..vN.wav (do voice_supertonic.py, uma fala por linha do roteiro)
  <grupos>: quantas falas tem cada cena, ex. "2,2,2,...,1" (gancho=2, cada fato=2, final=1)
Corta o silêncio das pontas, 0.3s antes de cada fala, 0.7s entre falas da mesma cena,
2.0s no fim de cada cena (1.6s no fim do vídeo). Gera <pasta>/narr.wav e imprime as durações das cenas."""
import subprocess, sys
d = sys.argv[1]; grupos = [int(x) for x in sys.argv[2].split(",")]
i = 0; files = []; durs = []
for gi, n in enumerate(grupos):
    tot = 0
    for j in range(n):
        post = (1.6 if gi == len(grupos) - 1 else 2.0) if j == n - 1 else 0.7
        af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
              "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
              f"adelay=300:all=1,apad=pad_dur={post}")
        out = f"{d}/p{i}.wav"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{d}/voz/v{i}.wav","-af",af,"-ar","44100","-ac","2",out],check=True)
        tot += float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out]))
        files.append(f"p{i}.wav"); i += 1
    durs.append(round(tot, 3))
open(f"{d}/list.txt","w").write("".join(f"file '{f}'\n" for f in files))
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-i",f"{d}/list.txt","-c","copy",f"{d}/narr.wav"],check=True)
print(",".join(map(str,durs)), round(sum(durs),2))
