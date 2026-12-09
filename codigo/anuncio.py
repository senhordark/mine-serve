"""Chamada de ~3 s da loja Autodigital no FIM do vídeo (pedido do dono em 09/12/2026).
Vale a partir do vídeo das 17h47 de 09/12/2026, em TODOS os vídeos (curtos e longos).

Uso: python3 anuncio.py <video.mp4> <fala.wav|-> <saida.mp4> ["linha da tela"]
  <video.mp4>  vídeo já finalizado (saída do finalizar.sh / finalizar_longo.sh)
  <fala.wav>   a fala da chamada, gerada com a MESMA voz do vídeo (ElevenLabs ou Piper Jeff), ou "-" sem fala
  <saida.mp4>  vídeo final com a chamada colada no fim
  linha da tela (opcional): padrão "Ofertas de Natal · link na bio".
     Se o assunto do vídeo combinar com uma categoria da loja, use a categoria, ex.:
     "Ofertas para pets · link na bio" (gatos, cães), "Ofertas para casa · link na bio",
     "Ofertas de tecnologia · link na bio" (tecnologia, espaço).

Fala (uma linha, gerada com a mesma voz do vídeo, conferida pelo Whisper com a Jeff em 09/12/2026):
  padrão:          "Ofertas de Natal na loja Auto Digital. O link está no perfil."
  com categoria:   "Ofertas para casa na loja Auto Digital. O link está no perfil."
  Com a voz Jeff, escreva "Auto Digital" separado e "O link está no perfil" (ela erra "Autodigital",
  "achados" e "link na bio"). Com o ElevenLabs pode ser "Ofertas de Natal na Autodigital. Link na bio."
  Depois de 25/12, troque "de Natal" por "imperdíveis" (tela: "Ofertas imperdíveis · link na bio").
Duração da cena: fala + 0,85 s (inclui 0,25 s antes), mínimo 3,0 s e máximo 5,0 s
(09/12: a fala da Jeff tem ~4,2 s e seria cortada com o máximo antigo de 4,0 s).
"""
import sys, os, subprocess, math, tempfile
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_corvo as C
from make import ease_out, ease_back, text_sprite, pill_sprite, with_alpha, f_title_s, f_body, f_label

W, H, FPS = C.W, C.H, C.FPS
YELLOW, WHITE, SOFT = C.YELLOW, C.WHITE, C.SOFT
SITE = "autodigital.com.br"

def dur_of(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p]))

def main():
    if len(sys.argv) < 4: sys.exit(__doc__)
    video, fala, saida = sys.argv[1], sys.argv[2], sys.argv[3]
    linha = sys.argv[4] if len(sys.argv) > 4 else "Ofertas de Natal · link na bio"
    tmp = tempfile.mkdtemp(prefix="anuncio_")

    # 1) fala: corta silêncio das pontas, 0,25 s antes
    voz = None
    if fala != "-":
        voz = f"{tmp}/voz.wav"
        af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
              "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
              "adelay=250:all=1")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", fala, "-af", af, "-ar", "44100", "-ac", "2", voz], check=True)
    dur = min(5.0, max(3.0, (dur_of(voz) + 0.85) if voz else 3.0))

    # 2) cena: fundo roxo do canal, corvo, pílula AUTODIGITAL, site grande, linha da chamada
    pill = pill_sprite("AUTODIGITAL", f_label, (20, 30, 50), YELLOW)
    site = text_sprite(SITE, f_title_s, WHITE, 960, spacing=1.05, align="center")
    sub = text_sprite(linha, f_body, SOFT, 940, spacing=1.3, align="center")
    n = int(round(dur * FPS))
    cena = f"{tmp}/cena.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", "-r", str(FPS), cena], stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        fr = C.BG.copy(); fr.alpha_composite(C.rays(t)); C.draw_parts(fr, t)
        # corvo entra por baixo e balança
        e = ease_back(t / 0.6)
        C.paste_crow(fr, W / 2, 1380 + (1 - e) * 500, 620, t, angle=math.sin(t * 3.2) * 6)
        y = 470
        for i, sp in enumerate([pill, site, sub]):
            k = ease_out((t - 0.05 - i * 0.12) / 0.45)
            if k > 0.01: fr.alpha_composite(with_alpha(sp, k), (int((W - sp.width) / 2), int(y + (1 - k) * 60)))
            y += sp.height + (36 if i == 0 else 40)
        # botão "link na bio" pulsando
        d = ImageDraw.Draw(fr)
        pulse = 1 + 0.04 * math.sin(t * 6)
        bw, bh, cy = 520 * pulse, 110 * pulse, y + 90
        a = ease_out((t - 0.45) / 0.4)
        if a > 0.01:
            btn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
            bd.rounded_rectangle((W / 2 - bw / 2, cy - bh / 2, W / 2 + bw / 2, cy + bh / 2), radius=int(bh / 2), fill=YELLOW)
            tx = "LINK NA BIO ↗"
            bd.text((W / 2 - f_label.getlength(tx) / 2, cy - 22), tx, font=f_label, fill=(20, 30, 50))
            fr.alpha_composite(with_alpha(btn, a))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close()
    if p.wait() != 0: sys.exit("ffmpeg falhou na cena")

    # 3) áudio da cena: fala (mesmo volume do vídeo) sobre um acorde suave com fade
    aud = f"{tmp}/cena.wav"
    pad = (f"sine=f=220:d={dur},volume=0.05[a1];sine=f=277.18:d={dur},volume=0.04[a2];"
           f"sine=f=329.63:d={dur},volume=0.04[a3];[a1][a2][a3]amix=inputs=3:normalize=0,"
           f"afade=t=in:d=0.3,afade=t=out:st={dur-0.8}:d=0.8,aformat=sample_rates=44100:channel_layouts=stereo[pad]")
    if voz:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voz, "-filter_complex",
                        pad + f";[0:a]volume=1.5,apad=whole_dur={dur}[v];[v][pad]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                        "-map", "[a]", "-t", str(dur), aud], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-filter_complex", pad, "-map", "[pad]", "-t", str(dur), aud], check=True)

    # 4) cola no fim (reencoda tudo com os mesmos parâmetros)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", cena, "-i", aud, "-filter_complex",
                    "[0:v]fps=30,scale=1080:1920,setsar=1[v0];[0:a]aresample=44100,aformat=channel_layouts=stereo[a0];"
                    "[1:v]fps=30,setsar=1[v1];[v0][a0][v1][2:a]concat=n=2:v=1:a=1[v][a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida], check=True)
    print(f"chamada: {dur:.2f}s  total: {dur_of(saida):.2f}s  -> {saida}")

if __name__ == "__main__":
    main()
