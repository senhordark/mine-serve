# VOZ RESERVA ATUAL: Piper "pt_BR-jeff-medium", escolhida pelo dono em 08/12/2026 (ouviu amostras
# lado a lado com a Supertonic, Faber e Cadu e preferiu a Jeff). Usar quando o ElevenLabs falhar ou
# faltar crédito. Roda offline, na própria máquina, e é rápida (segundos por fala).
#
# Preparo (uma vez por sessão):
#   pip install "piper-tts==1.9.0" "sherpa-onnx==2.0.3" soundfile librosa num2words --break-system-packages -q
#   curl -sSLO https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-pt_BR-jeff-medium.tar.bz2
#   curl -sSLO https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
#   tar xjf vits-piper-pt_BR-jeff-medium.tar.bz2; tar xjf sherpa-onnx-whisper-small.tar.bz2
#
# Uso: python3 voice_piper.py <pasta_jeff> <pasta_whisper|-> <roteiro.txt> <pasta_saida> [tentativas=3]
#   <pasta_jeff> = vits-piper-pt_BR-jeff-medium ; use "-" no lugar da pasta do Whisper para pular a conferência.
#   roteiro.txt: uma fala por linha. Gera v0.wav, v1.wav... (22 kHz), compatível com montar_voz.py.
#   Imprime, por fala, o erro (WER) da melhor versão e o texto ouvido; no fim, a lista de durações.
#   Fala com WER > 0.10 = reescreva a frase mais simples e gere de novo só ela.
# REGRAS DO ROTEIRO (aprovadas pelo dono em 09/12/2026): números SEMPRE por extenso; nada de siglas, nomes
# estrangeiros ou nomes com número colado na narração (podem ficar só no texto da tela).
#   - Diga "curiosidades", NUNCA "fatos": a Jeff pronuncia "fatos" mal ("facos").
#   - Frases curtas; evite palavras raras ou regionais na narração (nomes difíceis só no texto da tela).
#   - Fim do gancho no estilo aprovado: "E tem mais: separei seis curiosidades sobre ela que vão te surpreender."
# v2 (09/12/2026, pedido do dono: "pausas artificiais"): "Um: ..." vira "Um, ..." (sem parada seca depois
# do número), fala ~7% mais rápida, mais variação de entonação e pausas curtas entre frases.
import sys, os, json, re, glob, unicodedata
import numpy as np, soundfile as sf
from piper_tts import PiperVoice, SynthesisConfig

D, WD, roteiro, out = sys.argv[1].rstrip("/"), sys.argv[2].rstrip("/"), sys.argv[3], sys.argv[4]
N = int(sys.argv[5]) if len(sys.argv) > 5 else 3
os.makedirs(out, exist_ok=True)
voice = PiperVoice.load(glob.glob(D + "/*.onnx")[0])
rec = None
if WD != "-":
    import librosa, sherpa_onnx
    from num2words import num2words
    WD += "/"
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=WD + "small-encoder.int8.onnx", decoder=WD + "small-decoder.int8.onnx", tokens=WD + "small-tokens.txt",
        language="pt", task="transcribe", num_threads=2)

def norm(t):
    from num2words import num2words
    t = re.sub(r"(\d+)[.,](\d+)", r"\1 vírgula \2", t)
    t = re.sub(r"\d+", lambda m: " " + num2words(int(m.group()), lang="pt_BR") + " ", t)
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z ]", " ", t)
    return [{"para": "pra", "ta": "esta", "tá": "esta"}.get(x, x) for x in t.split()]

def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    dp = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, dp[0] = dp[0], i
        for j in range(1, len(h) + 1):
            cur = min(dp[j] + 1, dp[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, dp[j] = dp[j], cur
    return dp[len(h)] / max(1, len(r))

NUMS = r"^(Um|Dois|Três|Quatro|Cinco|Seis|Sete|Oito|Nove|Dez|Onze|Doze|Treze|Catorze|Quinze)\s*:\s*"

def synth(t):
    t = re.sub(NUMS, r"\1, ", t)
    cfg = SynthesisConfig(length_scale=0.93, noise_scale=0.75, noise_w_scale=1.0, sentence_silence=0.12)
    parts = [c for c in voice.synthesize(t, syn_config=cfg)]
    y = np.concatenate([c.audio_float_array for c in parts]).astype(np.float32)
    return y, parts[0].sample_rate

lines = [l.strip() for l in open(roteiro, encoding="utf-8") if l.strip()]
lens = []
for i, t in enumerate(lines):
    best = None
    for k in range(N if rec else 1):
        y, sr = synth(t)
        heard, e = "", 0.0
        if rec:
            s = rec.create_stream(); s.accept_waveform(16000, librosa.resample(y, orig_sr=sr, target_sr=16000))
            rec.decode_stream(s); heard = s.result.text.strip(); e = wer(t, heard)
        if best is None or e < best[0]: best = (e, y, sr, heard)
        if e == 0: break
    e, y, sr, heard = best
    sf.write(f"{out}/v{i}.wav", y, sr); lens.append(round(len(y) / sr, 2))
    print(f"v{i} WER={e:.2f} tentativas={k + 1} | {heard}", flush=True)
print(json.dumps(lens))
