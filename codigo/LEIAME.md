# Pipeline de Reels/Shorts — @jonas.ia_6 / canal Jonas.ia-

- make_corvo.py: modelo principal (mascote corvo, fundo roxo, texto no topo, ilustração por fato, barra de progresso).
  Uso: `python3 make_corvo.py durs d0,d1,...,d6` renderiza cenas em outc/ (1080x1920, 30fps).
- make.py: funções compartilhadas (fontes Inter, text_sprite, pill_sprite, easing) — make_corvo importa dele.
- audio.py: trilha sintetizada (Am-F-C-G + arpejo + bolhas). Ajustar `durs` e o caminho de saída.
- voice_piper.py: VOZ RESERVA ATUAL — Piper "pt_BR-jeff-medium" (offline, rápida), escolhida pelo dono em 08/12/2026. Usar quando o ElevenLabs falhar ou faltar crédito. Instruções no topo do arquivo. Gera v0.wav... compatível com montar_voz.py.
- voice_supertonic.py: voz reserva ANTERIOR (Supertonic 3, sid 5). Só usar se a Piper Jeff falhar.
- voice.py: Kokoro (voz antiga, NÃO usar: o dono acha robótica).
- Ritmo aprovado: narração com atempo 0.92, 0.35s antes de cada fala e 1.15s de pausa depois de cada fato.
- Voz principal: ElevenLabs, voz "Fernando Borges" (voice_id 6pQlwCgfwffNdI3jjzM6), modelo eleven_v4.

## Vídeos LONGOS (~6 min, a cada 3 dias, pedido do dono em 08/12/2026)
- make_longo.py: modelo do vídeo longo (17 cenas: gancho, 15 fatos, final; barra de progresso de 15 segmentos; pílula com o número-chave).
- montar_longo.py <pasta> 2,2,...,1: monta a narração com várias falas por cena (0.7s entre falas, 2.0s entre cenas) e imprime as durações.
- finalizar_longo.sh <pasta> <durs> <saida.mp4>: igual ao finalizar.sh, para qualquer número de cenas (trilha com acordes a cada ~6s).
- Roteiro modelo: roteiros/2026-12-08_LONGO_animais100anos_narracao.txt (33 falas, ~800 palavras → ~6 min com a voz reserva).
- A voz reserva demora ~40-70 min para 33 falas: rodar em segundo plano (nohup) e acompanhar o log.

## Chamada da loja Autodigital no fim (pedido do dono em 09/12/2026)
- A partir do vídeo das 17h47 de 09/12/2026, TODO vídeo (curto e longo) termina com a chamada de 3–4 s.
- anuncio.py <video.mp4> <fala.wav> <saida.mp4> ["linha da tela"] — instruções e textos no topo do arquivo.
- Fala com a voz Jeff: "Ofertas de Natal na loja Auto Digital. O link está no perfil." (conferida pelo Whisper).
- Legenda do Instagram: terminar com "🎁 Ofertas de Natal na Autodigital: link na bio!"
- Descrição do YouTube: terminar com "🎁 Ofertas de Natal: https://autodigital.com.br"

## Jogos e filmes (pedido do dono em 15/12/2026)
- Jogos (videogames) e filmes/séries também entram como assunto, com fatos verificáveis (sem boatos, vazamentos ou spoilers).
- Na tela: nada de personagens, logos, capas, pôsteres ou cenas; só ilustrações genéricas originais (controle, claquete, pipoca, tela de cinema, troféu, ingresso). O nome do título pode aparecer escrito.
- Com a voz Jeff, não falar o nome estrangeiro do jogo/filme na narração ("o novo jogo de corrida"); o nome fica só na tela.
