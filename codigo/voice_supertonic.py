# Voz reserva: Supertonic 3 (sherpa-onnx), voz "masc1" = sid 5, escolhida pelo dono em 28/11/2026.
# Usar SÓ quando o ElevenLabs falhar ou estiver sem crédito. speed 1.0, lang "pt".
#
# v2 (28/11/2026): o Supertonic às vezes "trava" ou engole números (sai aleatório a cada geração).
# Por isso cada fala é gerada várias vezes e um reconhecedor de voz (Whisper small, via sherpa-onnx)
# confere o que foi dito; fica a versão mais fiel ao roteiro.
# REGRAS DO ROTEIRO para esta voz:
#   - Números SEMPRE por extenso ("duzentos e vinte e cinco"); dígitos saem errados.
#   - Evite nomes com número colado ("Venera 13"), siglas e palavras estrangeiras.
#   - Prefira números redondos e curtos ("quase duzentos e cinquenta dias" em vez de "duzentos e quarenta e três").
#
# Preparo (uma vez por sessão):
#   pip install "sherpa-onnx==2.0.3" soundfile librosa num2words --break-system-packages -q
#   curl -sSLO https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2
#   curl -sSLO https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
#   tar xjf sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2; tar xjf sherpa-onnx-whisper-small.tar.bz2
#
# Uso: python3 voice_supertonic.py <pasta_tts> <pasta_whisper> <roteiro.txt> <pasta_saida> [tentativas=6]
#   roteiro.txt: uma fala por linha (8 linhas: gancho, Um..Seis, final).
#   Gera v0.wav..v7.wav (24 kHz). Imprime, por fala, o erro (WER) da melhor versão e o texto ouvido;
#   no fim imprime a lista de durações. Fala com WER > 0.10 = reescreva a frase e gere de novo.
import sys, os, json, re, unicodedata
import numpy as np, soundfile as sf, librosa, sherpa_onnx
from num2words import num2words

D, WD, roteiro, out = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/", sys.argv[3], sys.argv[4]
N = int(sys.argv[5]) if len(sys.argv) > 5 else 6
os.makedirs(out, exist_ok=True)
tts = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
    supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(
        duration_predictor=D + "duration_predictor.int8.onnx", text_encoder=D + "text_encoder.int8.onnx",
        vector_estimator=D + "vector_estimator.int8.onnx", vocoder=D + "vocoder.int8.onnx",
        tts_json=D + "tts.json", unicode_indexer=D + "unicode_indexer.bin", voice_style=D + "voice.bin"),
    num_threads=2, provider="cpu")))
rec = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=WD + "small-encoder.int8.onnx", decoder=WD + "small-decoder.int8.onnx", tokens=WD + "small-tokens.txt",
    language="pt", task="transcribe", num_threads=2)

def norm(t):
    t = re.sub(r"(\d+)[.,](\d+)", r"\1 vírgula \2", t)
    t = re.sub(r"\d+", lambda m: " " + num2words(int(m.group()), lang="pt_BR") + " ", t)
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z ]", " ", t)
    w = [{"para": "pra", "ta": "esta", "tá": "esta"}.get(x, x) for x in t.split()]
    return w

def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    dp = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, dp[0] = dp[0], i
        for j in range(1, len(h) + 1):
            cur = min(dp[j] + 1, dp[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, dp[j] = dp[j], cur
    return dp[len(h)] / max(1, len(r))

lines = [l.strip() for l in open(roteiro, encoding="utf-8") if l.strip()]
lens = []
for i, t in enumerate(lines):
    best = None
    for k in range(N):
        g = sherpa_onnx.GenerationConfig(); g.sid = 5; g.num_steps = 16; g.speed = 1.0; g.extra["lang"] = "pt"
        a = tts.generate(t, g); y = np.array(a.samples, dtype=np.float32)
        s = rec.create_stream(); s.accept_waveform(16000, librosa.resample(y, orig_sr=a.sample_rate, target_sr=16000))
        rec.decode_stream(s); heard = s.result.text.strip(); e = wer(t, heard)
        # "travadas": número partido ("220 e 5") ou pausas no meio da frase fora da pontuação
        e += 0.05 * len(re.findall(r"\d+\s+e\s+\d+", heard))
        y16, _ = librosa.effects.trim(librosa.resample(y, orig_sr=a.sample_rate, target_sr=16000), top_db=40)
        iv = librosa.effects.split(y16, top_db=35)
        gaps = sum(1 for j in range(len(iv) - 1) if (iv[j + 1][0] - iv[j][1]) / 16000 > 0.3)
        e += 0.03 * max(0, gaps - len(re.findall(r"[.,:;!?]", t)))
        if best is None or e < best[0]: best = (e, y, a.sample_rate, heard)
        if e == 0: break
    e, y, sr, heard = best
    sf.write(f"{out}/v{i}.wav", y, sr); lens.append(round(len(y) / sr, 2))
    print(f"v{i} WER={e:.2f} tentativas={k + 1} | {heard}", flush=True)
print(json.dumps(lens))
