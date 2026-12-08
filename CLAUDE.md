# videos-auto — produção diária de vídeos animados (Bruno)

Repositório do pipeline que gera 1 vídeo por dia para cada um dos 3 canais do YouTube do Bruno
e agenda a postagem no Buffer. Toda a comunicação com o Bruno é em **português do Brasil**, curta e direta.

## Estrutura
- `engine/` — motor de animação (Python + SVG → rsvg-convert → PIL → ffmpeg). Personagens em `chars.py`,
  cenários em `bg*.py` (cumulativos: `bg17.py` importa todos os anteriores), `render.py`, `motion.py` (animação fluida),
  `sfx.py` (efeitos sintetizados), `pipeline.py` (prep/mix), `scenes_exemplo.py` (exemplo completo de cenas).
- `canais/<canal>/roteiros/NN-titulo.txt` — roteiro exato que o Bruno grava (texto falado, sem título).
- `canais/<canal>/audios/NN-titulo.mp3` — narração gravada pelo Bruno no ElevenLabs (mesmo nome do roteiro).
- `canais/<canal>/feitos/` — roteiro + áudio já transformados em vídeo.
- `config.json` — IDs do Buffer, horário de postagem, categorias e hashtags.
- Branch `videos` (órfã, force-push diário): hospeda os MP4 do dia em URL pública para o Buffer baixar.

## Rotina diária (tarefa agendada)
Preparação: `pip install --break-system-packages -q librosa scipy` (se faltar). `rsvg-convert` e `ffmpeg` já existem.

Para CADA canal em `config.json` (filmes, curiosidades, anime):
1. Pegue o menor `NN` que tenha **roteiro e áudio** com o mesmo nome. Se não houver áudio, pule o canal e avise.
2. `cp -r engine /tmp/wk_<canal> && cd /tmp/wk_<canal>` e
   `python3 pipeline.py prep <audio.mp3> <roteiro.txt>`. A voz final (sem silêncios) deve ter ≤ 150 s.
3. Crie `scenes.py` começando com `from scene_base import *` (exemplos reais em `canais/*/feitos/*.scenes.py`). Regras:
   - ~45–60 cenas; cada `at=` é um trecho literal do roteiro, **na ordem da narração** (casamento sequencial).
   - Personagens e designs **originais** (chibi do nosso estilo). Nunca copiar visual de personagens de anime/filme,
     logos, emblemas ou artes existentes. Pessoas reais: só versões genéricas.
   - Violência sempre implícita (flash, tela escura, tint vermelho) — nada de sangue/armas explícitos.
   - Novos personagens: adicione em `chars.py` (dict CHARS). Novos cenários: crie `bgNN.py` importando o último.
   - Use `cam`, `fx`, `tint`, `shake`, `flash`, `glow`, `sfx=[(nome, offset, vol)]`, `expr2`, `no_gesture`, props `P()`.
4. `python3 render.py --preview` e monte uma folha de contato
   (`ffmpeg -pattern_type glob -i 'preview/*.jpg' -vf scale=180:-1,tile=10x6 -frames:v 1 /tmp/pv.jpg`). Olhe a imagem e
   corrija: texto cortado, props fora do quadro, personagem invisível no fundo escuro, cenas vazias sem motivo.
5. `python3 pipeline.py mix` (voz + efeitos, **sem música** — músicas comerciais geram reclamação de direitos autorais).
6. `OUT=out/render.mp4 python3 render.py`. Confira duração (≤150 s) e uma tira de frames.
6b. **Capa (thumb)**: com `thumb.make_thumb("out/capa.jpg", bg_svg, título, actors, accent, badge)` crie uma capa
   1080x1920: 2–3 linhas CURTAS em MAIÚSCULAS que despertem curiosidade (≠ do título do vídeo, sem mentir), o personagem
   principal grande com expressão forte (surprised/creepy/evil/cry), cenário marcante do próprio vídeo, cor de destaque
   na última linha, `badge` opcional ("SPOILER", "REAL", "FINAL"). Olhe a imagem e corrija se o texto cobrir rostos.
   Depois `thumb.stamp_first_frame("out/render.mp4", "out/capa.jpg", "out/final.mp4")` (capa nos 2 primeiros frames).
7. Publique o MP4 no branch `videos` com nome `<canal>-AAAA-MM-DD.mp4` (branch órfão; force-push). Antes, baixe os
   arquivos atuais do branch e MANTENHA os dos últimos 2 dias (posts podem ainda não ter sido publicados); apague só os mais antigos. URL: `https://raw.githubusercontent.com/Bruunios/videos-auto/videos/<arquivo>`. Confirme com `curl -I` (200).
8. Buffer `create_post`: `channelId` do config, `schedulingType: automatic`, `mode: customScheduled`,
   `dueAt` = hoje no `horario_postagem` (09:00, fuso -03:00; se já passou, +30 min a partir de agora),
   `assets: [{video: {url, metadata: {thumbnailOffset: 0}}}]`, `metadata.youtube = {type: "short", title (≤100 caracteres, chamativo, sem clickbait falso),
   categoryId, privacy: "public", madeForKids: false}`, `text` = 1–2 frases de descrição + hashtags do canal.
9. Mova roteiro e áudio para `feitos/`, faça commit no `main` (inclua personagens/cenários novos reutilizáveis em `engine/`)
   e push.
10. No fim, mande ao Bruno um resumo: título de cada vídeo, horário agendado e qualquer canal pulado (e por quê).
   Anexe os 3 MP4 e as 3 capas (SendUserFile) para ele conferir antes do horário. Lembre que, se o YouTube não
   usar a capa sozinho, ele pode trocá-la no app do YouTube (Short → editar → capa → adicionar da galeria).
   Publique também as capas no branch `videos` como `<canal>-AAAA-MM-DD-capa.jpg`.

## Escrever roteiros (quando o Bruno pedir mais)
- 330–380 palavras (≈2:00–2:25 depois do corte de silêncios). Gancho em pergunta na 1ª frase, história clara em ordem,
  fecho com pergunta ao público. Números por extenso quando ficam estranhos falados.
- Salve em `canais/<canal>/roteiros/NN-titulo.txt` continuando a numeração. Sem título dentro do arquivo.

## Dicas técnicas conhecidas
- Legenda sincroniza por DP palavra×trechos de fala + refino por núcleos silábicos (`refine.py`).
- Cache de SVG rasterizado em `cache/` (por MD5). Render de ~2 min de vídeo leva ~4 min.
- Commits terminam com:
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
