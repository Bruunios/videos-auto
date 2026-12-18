# videos-auto — produção diária dos canais INEXPLICÁVEL, ARQUIVO e PSIQUE (Bruno)

> **18/12/2026: INEXPLICÁVEL, ARQUIVO e PSIQUE foram ENCERRADOS pelo Bruno** (tarefa agendada desligada; ele vai tirar
> os perfis do Buffer). O foco agora são os canais de animação (seção no fim). A rotina abaixo fica só como referência
> (pesquisa, voz, Buffer, Regra de dinâmica) — não produza nem poste vídeos desses 3 canais.

Toda a comunicação com o Bruno é em **português do Brasil**, curta e direta. Objetivo dele: crescer e ganhar dinheiro
com os vídeos — gancho forte, assunto em alta, nada de informação falsa.

Canais (config.json → `canais`): **inexplicavel** (mistérios), **arquivo** (história e guerras), **psique**
(psicologia/comportamento/relacionamentos). 1 vídeo por canal por dia, **segunda a sábado** (domingo não posta).
Cada vídeo vai para YouTube Shorts, Instagram Reels e TikTok, pelo Buffer, em horários diferentes por plataforma
(Brasília; `config.json → horarios`): TikTok 08:00, YouTube 15:00, Instagram 19:00; sábado TikTok 11:00 e Instagram 21:00.

Os canais antigos (Filme em Minutos, ImaginaSó, Studio Anime Flash; pasta `engine/` + `canais/`) estão PARADOS, em
preparação para voltar com o motor de animação v2 (ver "Canais de animação" no fim). Na rotina diária, de `engine/`
só se usa: alinhamento da voz (audio_cut/align2/refine), a fonte Poppins e a trava `checa_parado.py`.

## Regra de dinâmica — TODOS os vídeos (pedido do Bruno em 18/12)
Nos vídeos que fazem sucesso, a todo momento está acontecendo algo. Então:
- **algo novo na tela a cada 1 s no máximo**: gesto/pose numa palavra forte, objeto ou foto entrando, ícone,
  carimbo, onomatopeia, troca de expressão, contador, traço de caneta;
- **câmera troca de enquadramento a cada ~2 s** (punch-in, pan, zoom) e **a cena/segmento troca a cada 2–4 s**;
  o 1º quadro já começa em ação;
- **personagem nunca congelado** (animação): respira, pisca, fala com a boca, e tem movimento secundário (cabelo,
  gravata, braço que balança e assenta depois do gesto);
- **todo evento visual tem efeito sonoro** (baixo, por baixo da voz);
- **trava antes de publicar**: `python3 $REPO/engine/checa_parado.py <video sem legenda> 1.0` (REPO =
  /home/claude/videos-auto). Ela compensa o movimento da câmera e ignora a faixa da legenda; se acusar trecho
  parado, ponha um evento nele e renderize só esse segmento de novo. Não publique com trecho > 1,5 s parado.

## Estrutura
- `colagem/` — o estilo atual (colagem de papel antigo, fotos reais recortadas, caneta, carimbos, stop-motion):
  `kit.py` (peças, segmentos, câmera, tema do canal), `rodar.py` (prep/quadros/video/final), `capa.py`,
  `fotos.py` (Wikimedia/NASA), `legenda_karaoke.py`, `sfx_col.py`, `marcas/` (logos), `exemplos/` (cenas completas),
  `trilhas/<canal>/` (músicas originais geradas no Higgsfield, sem direitos de terceiros).
- O motor de colagem vem do repositório público paullabs/edit-labs-ai (não copiar para cá; clonar em /tmp):
  `GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/paullabs/edit-labs-ai /tmp/edit-labs-ai`
  Manual do motor: `/tmp/edit-labs-ai/plugins/edit-labs-ai/motor/colagem/LEIA.md` (leia uma vez se for mexer fundo).
- `historico.json` — temas já feitos por canal (não repetir). `diario/AAAA-MM-DD/<canal>/` — roteiro, cenas.py,
  video.json, créditos das fotos (o MP4 NÃO vai para o main).
- Branch `videos` (órfão, force-push): MP4 e capas do dia, URL pública para o Buffer baixar.

## Preparação (uma vez por execução)
```
pip install --break-system-packages -q librosa scipy rembg[cpu]
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/paullabs/edit-labs-ai /tmp/edit-labs-ai
export C=/home/claude/videos-auto/colagem
```

## Rotina diária — para CADA canal (inexplicavel, arquivo, psique)
1. **Tema em alta.** PRIMEIRO rode `python3 $C/tendencias.py` (buscas em alta no Google Brasil + artigos mais lidos
   da Wikipédia em português ontem — os 2 domínios estão liberados) e veja o que serve para cada nicho. Depois pesquise
   (WebSearch, várias buscas) o que está em alta HOJE no nicho do canal (`nicho` no config): notícia recente,
   documentário/série lançado, assunto viral no TikTok/YouTube Brasil; aniversário de evento só se nada disso render.
   Veja também os canais de `referencias.md` (vídeos recentes com mais views, pela página do vidIQ via web-fetch):
   que temas e ganchos estão rendendo no nicho — adapte a ideia, nunca copie roteiro/imagem.
   Escolha 1 tema com história forte, verificável e que renda imagens livres. Não repita nada de `historico.json`.
   Confira os fatos em 2+ fontes; nada de inventar números, datas ou citações. Anote em video.json `origem_tema`
   (tendência Google/Wikipédia, notícia, série, data comemorativa) para comparar depois o que rende mais views.
   **INEXPLICÁVEL — curiosidade que prende até o fim (pedido do Bruno em 16/12):** nada de casos aleatórios/obscuros.
   Priorize o que o público já tem curiosidade: espaço e fenômenos que ninguém explica (sinais como o "Wow!",
   objetos interestelares como 'Oumuamua e 3I/ATLAS, estrela de Tabby, luzes no céu), alienígenas e OVNIs/UAPs
   (casos oficiais, relatórios do Pentágono/NASA, Roswell, Varginha), e curiosidades bizarras com um mistério no fim.
   Ganchos tipo "a NASA não consegue explicar...". Sempre separando fato de boato.
   **Todos os canais:** nada de acontecimentos envolvendo crianças (crimes, abusos, mortes, desaparecimentos), mesmo que
   estejam em alta.
   **PSIQUE — está indo bem (16/12):** manter a linha de temas relevantes do dia a dia ligados à época (ex.: efeito
   recomeço, por que o ano passa voando), com estudos. Use `tendencias.py` quando ajudar a achar o assunto do momento.
   **ARQUIVO — variar (pedido do Bruno em 16/12):** nada de virar canal de "história de alemão"/2ª Guerra. Reveze:
   Guerra Fria (espiões, corrida espacial, crise dos mísseis, Muro de Berlim), grandes nomes que fizeram história
   (Einstein, Tesla, Marie Curie, Santos Dumont, Da Vinci...), impérios e civilizações antigas, história do Brasil,
   outras guerras. 2ª Guerra/Alemanha no máximo 1 vez por semana — confira em `historico.json` antes de escolher.
2. **Roteiro** (`roteiro.txt`): **175–200 palavras (≈62–75 s; NUNCA abaixo de 61 s — o TikTok só paga vídeos com 1 min ou mais)**, português do Brasil falado. Vídeos de 2 min
   perderam o público nos primeiros segundos (média de 3–16 s assistidos em 15/12): curto e direto.
   1ª frase = gancho com no máximo 12 palavras — o fato mais chocante logo de cara, sem introdução nem "hoje vamos
   falar"; a cada 2–3 frases uma nova virada/curiosidade; história em ordem, frases curtas; números por extenso quando soarem melhor falados;
   fecha com pergunta ao público. Sem título dentro do arquivo. PSIQUE: nada de diagnóstico, cite estudos de forma
   simples. INEXPLICÁVEL: separe fato de boato ("dizem que...", "a explicação oficial é...").
3. **Voz (Higgsfield)**: `generate_audio` com `config.json → voz` (model text2speech_v2, variant, voice_type,
   voice_id) e o roteiro inteiro como prompt, `use_unlim: false`. Espere com `jobs_wait`, baixe o MP3 com curl
   (`result_url`, host d8j0ntlcm91z4.cloudfront.net) para `voz.mp3`. Custa ~6 créditos. Se falhar 2x, pule o canal.
4. Pasta de trabalho: `W=/tmp/w_<canal> && mkdir -p $W/fotos && cd $W`, `video.json` = `{"canal": "<canal>"}`,
   copie `roteiro.txt` e rode `python3 $C/rodar.py prep voz.mp3` → `audio/words.json` e `audio/voice.wav`
   (voz ≤ 80 s). Depois `python3 $C/rodar.py frases` para ver os tempos.
5. **Fotos** (6–10 por vídeo), nesta ordem (uma fonte por vez, NUNCA buscas/downloads do Wikimedia em paralelo):
   a) **acervo** (fotos já usadas, branch `acervo`): `fotos.py acervo_busca "termo"` → `fotos.py acervo_pega <nome> <CHAVE>`.
   b) **Openverse** (Flickr, museus, rawpixel, Wikimedia; já filtra só CC0/PD/BY/BY-SA): `fotos.py ov "termo em inglês"
      [n] [fonte]` → `fotos.py ov_baixa <nome> <ID>` (sai com ~1000 px). Ótimo para cenas genéricas (PSIQUE) e fotos
      militares do Flickr (`fonte` = flickr). Retratos históricos em domínio público quase não aparecem aqui → Wikimedia.
   c) **Wikimedia**: `fotos.py busca "termo em inglês"` + `fotos.py baixa <nome> "File:..."` (fila única com trava,
      20 s entre downloads; se der "Wikimedia não respondeu", volte ao Openverse em vez de insistir).
   d) **NASA**: `fotos.py nasa "termo"` + `fotos.py baixa_url <nome> <url ~medium.jpg>`.
   Objetos para recortar: `fotos.py recorta <nome>` → `<nome>.png` (o rembg falha em foto com céu/chão: aí use o cartão).
   Meta: pelo menos 6 fotos reais por vídeo (o Bruno prefere com fotos). Vídeo só com peças desenhadas é o ÚLTIMO
   recurso (todas as fontes falharam) e precisa ser avisado no resumo. Sem foto boa para um trecho? Use as peças desenhadas (documento, mapa_rio, visor, etiquetas, carimbos, letras, contadores).
   Nunca foto de pessoa comum/privada; pessoa real só em foto real. Rede liberada: wikimedia, api.openverse.org,
   images-api.nasa.gov, github (Flickr/loc.gov/s3 direto são bloqueados — por isso o Openverse baixa pela miniatura).
6. **Cenas** (`cenas.py`): `from kit import *` e uma lista `SEGS` de funções, uma por segmento (5–7 segmentos de
   7–12 s). Siga `colagem/exemplos/arquivo_exercito_fantasma.py` (copie o padrão, não o conteúdo). Regras:
   - segmentos contínuos: `Seg(nome, t0, t1, (largura, altura))`, t0 do 1º = 0, t0 seguinte = t1 anterior,
     múltiplos de 0,25 s; o último termina em `DUR`. Corte nos começos de frase.
   - cada evento visual cai no tempo da fala: `s.q("trecho literal da narração")` (palavras na ordem da narração).
   - **1º segundo = gancho**: o 1º segmento usa `fw, fh = abertura(s, "<foto mais forte>", ["FRASE CURTA", "DO
     GANCHO"], cx, cy, selo="...")` (foto grande + frase em letras grandes já no quadro 0 + impacto sonoro) e a câmera
     `rota(s, [(0, gancho_cam(cx, cy, fw, fh)), ...])`. Nada de título se escrevendo devagar no começo.
   - **ritmo**: algo novo na tela a cada ~1 s (foto, etiqueta, carimbo, traço, contador); 2–3 áreas por segmento.
     Use `rota(s, [(q, caixa), ...])` — já faz punch-in + whoosh a cada troca de área e começa em movimento.
     Carimbos já soam com impacto e letras com whoosh; mais efeitos com `s.som(classe, q)`: "impacto", "whoosh",
     "subida" (antes de revelação), "brilho", "grave" (momento chocante), "toque", "papel", "relogio", "obturador".
   - O TikTok costuma restringir imagens com símbolos nazistas (o ARQUIVO de 15/12 teve 0 views lá): nada de suástica/caveira da SS em close ou na capa.
   - 1–2 transições por segmento (`M.Transicao(q0, q1, "empurra"|"rasgo"|...)`).
   - o assunto fica na região REG (y 270–1250): a legenda karaokê entra depois, em y≈1395. Não ponha texto lá.
   - use as cores do tema (`CANETA`, `ANO_COR`; `s.traco`, `s.carimbo`, `s.circulo`, `s.letras` já usam).
   `python3 $C/rodar.py checa`.
7. **Prévia**: `python3 $C/rodar.py quadros` e OLHE cada `out/folha_N.jpg`. Corrija: assunto pequeno demais ou
   cortado, tela parada (nada novo) por >1 s (Regra de dinâmica), começo sem gancho visual no quadro 0, texto ilegível/sobreposto, foto errada para a fala. Repita só os segmentos mexidos
   (`quadros 3,5`).
8. **Render**: `python3 $C/rodar.py video` (~5 min), depois a trava de dinâmica:
   `python3 /home/claude/videos-auto/engine/checa_parado.py out/cenas.mp4 1.0` — trecho acusado: ache o segmento
   (tempos em `rodar.py frases`), ponha um evento (etiqueta, carimbo, foto, traço, troca de área na `rota`) e
   `python3 $C/rodar.py video N` só nele; repita até passar (no máximo 2 rodadas; o que sobrar entre 1 e 1,5 s pode ir,
   acima disso não). Enquanto isso, faça a **capa**: `python3 $C/capa.py <foto> "LINHA 1|LINHA 2|LINHA 3" [SELO]` → `out/capa.jpg`
   (2–3 linhas CURTAS em maiúsculas que despertem curiosidade sem mentir, ≠ do título; foto mais forte do vídeo;
   selo opcional: "REAL", "SECRETO", "CASO ABERTO"...). Olhe a capa. Depois `python3 $C/rodar.py final` →
   `out/final.mp4` (voz + efeitos + trilha original do canal em `colagem/trilhas/<canal>/`, revezando — NUNCA música comercial —, legenda karaokê, capa nos 2 primeiros quadros; `colagem/trilhas/uso.json` vai no commit). Confira duração,
   tamanho (< 100 MB) e uma tira de quadros (`ffmpeg -i out/final.mp4 -vf fps=1/10,scale=180:-1,tile=7x2 ...`).
9. **Publicar o arquivo**: no branch `videos` (órfão, force-push) mantenha só os arquivos dos últimos 2 dias e
   adicione `<canal>-AAAA-MM-DD.mp4` e `<canal>-AAAA-MM-DD-capa.jpg`. URL:
   `https://raw.githubusercontent.com/Bruunios/videos-auto/videos/<arquivo>`; confira com `curl -I` (200).
10. **Buffer** (organização 6b1755cd729451c1a87c434a; ids dos perfis em `config.json → canais.<canal>.buffer`):
    `upload_asset` com a URL do MP4 → espere `list_assets` dar "ready". Crie 3 posts `customScheduled`,
    `schedulingType: automatic`, `dueAt` HOJE `-03:00` no horário de CADA plataforma em `config.json → horarios` (sábado: `horarios.sabado`;
    se já passou: agora + 30 min),
    asset `{video: {id, metadata: {thumbnailOffset: 0}}}`:
    **Títulos CURTOS (pedido do Bruno em 17/12):** no máximo ~50 caracteres, a palavra que o pessoal pesquisa logo no
    começo ("Mistério", "Alienígenas", "NASA", "Einstein"...), sem parênteses com local/ano, sem clickbait falso.
    Ex.: "O farol onde 3 homens sumiram", "Alemães disfarçados de americanos", "Por que o ano passou voando?".
    - YouTube: `metadata.youtube = {type: "short", title (curto, ver acima), categoryId,
      privacy: "public", madeForKids: false}`, `text` = descrição.
    - Instagram: `metadata.instagram = {type: "reel", shouldShareToFeed: true}`, `text` = descrição.
    - TikTok: `metadata.tiktok = {title}` (curto, ver acima), `text` = descrição.
    **Descrição**: 2–3 frases que reforçam o gancho + pergunta para comentar + **5 hashtags de alcance** (nunca o
    nome do canal, ex. #psique — não traz busca nenhuma):
    - TikTok: a `hashtags_base` do nicho + `hashtags_tiktok` (#foryou) + 3 do tema.
    - Instagram e YouTube: a `hashtags_base` do nicho + 4 do tema (#foryou não ajuda lá).
    As do tema: pesquise as mais usadas no Brasil para o assunto (ex. #curiosidades, #segundaguerra, #misterios),
    em português, específicas o bastante para cair no público certo; sem #shorts no Instagram.
11. Grave em `diario/AAAA-MM-DD/<canal>/`: roteiro.txt, cenas.py, video.json (tema, título, descrição, hashtags,
    fontes consultadas, ids dos posts), fotos/creditos.json. Acrescente o tema em `historico.json`. Commit no `main`
    (melhorias reutilizáveis do kit também) e push. Guarde as fotos no acervo: na pasta de trabalho,
    `python3 $C/fotos.py acervo_guarda "<canal> AAAA-MM-DD"` (empurra o branch `acervo`).
12. **Resumo para o Bruno** (SendUserMessage + SendUserFile com os 3 `final.mp4` e as 3 capas): tema e título de
    cada canal, horários, créditos do Higgsfield restantes (`balance`) e qualquer problema/canal pulado.

Se algo falhar num canal, não poste vídeo quebrado: siga com os outros e explique no resumo.
Commits terminam com `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Dicas técnicas
- O motor desenha a 24 qps e sai a 28 qps; segmentos com t0/t1 múltiplos de 0,25 s juntam sem desvio.
- Render: ~1 s de vídeo por 4–5 s de máquina (2 processos). `quadros` é rápido; use bastante.
- Legenda karaokê é aplicada por cima do vídeo pronto (sincronia por quadro, palavra acende 0,06 s antes).
- Fundo escuro (INEXPLICÁVEL, PSIQUE): fotos em P&B; ARQUIVO: sépia. Cores em `config.json → tema`.
- Wikimedia: as miniaturas de 1280 px saem de upload.wikimedia.org/.../thumb/...; se der 429, espere minutos.

## Canais de animação (Filme em Minutos, ImaginaSó, Studio Anime Flash) — em preparação (18/12)
O Bruno escolheu o **motor melhorado** (`engine/`, v2: proporção adulta, rostos variados, cel shading, luz de cena,
sombra de contato, câmera na mão, chicote com borrão, granulado). Ainda não postam: primeiro deixar a animação boa.
Amostra de referência: os 22 s iniciais do Show de Truman (`canais/filmes/feitos/01-show-de-truman.*`).
Skills de apoio em `skills_animacao/` (MIT, leia a que servir ao trabalho do dia):
- `stick-figure/` — ritmo e cenários: começa em ação, troca a cada 2–4 s, câmera sempre andando, chicote, impacto =
  estouro + tremida + flash; `referencia/*.js` mostra como desenhar cenários ricos (camadas, textura, luz).
- `2d-character-rig-animation/` — personagem em peças com articulação, biblioteca de poses e de bocas, atuação
  preparação → ação → pausa → acomodação, ciclos (andar/correr).
- `animation-principles/` — os 12 princípios aplicados (tempo, arcos, sobreposição, apelo do personagem).
- `openmontage/` — `pose-library-design` (fichas de pose/expressão) e `character-animation-qa` (checagem por
  amostragem de quadros; a nossa versão é `engine/checa_parado.py`).
Regras extras das animações, além da Regra de dinâmica: gesto do personagem principal em cada palavra forte da fala
(não só a cada 1,25 s), objetos/ícones entrando por cima da fala, movimento secundário depois de cada gesto, e
roteiro de 60–75 s (nada de 2 min). Passar na `checa_parado.py` com limite 1,0 s antes de qualquer post.
Elenco (`engine/chars.py`, folha em `engine/elenco.jpg`): além dos antigos, 28 personagens adultos variados — voce,
amigo_ad, par, juiz_toga, rafa, bia, duda, jorge, marcao, lia, theo, nina, kenji, yumi, rocky, dona_cida, seu_ze,
dra_ana, detetive2, policial2, chef2, atleta, gamer, empresaria, fazendeiro, cientista, vilao, estudante2. Cabelos
novos: curly, afro, bald, buzz, fringe, mohawk, long_curly; extras: beard, mustache, freckles, earrings,
build (wide/slim). **Não repita o mesmo protagonista em vídeos seguidos do mesmo canal**; crie personagem novo
quando a história pedir (filme/anime: visual ORIGINAL nosso, nunca cópia do design oficial).
Trilhas ORIGINAIS (ElevenLabs Music no Higgsfield, 70 s, instrumentais): `engine/trilhas/<canal>/` (filmes,
curiosidades, anime; 5 cada). `python3 pipeline.py mix <canal>` escolhe a menos usada (registro em
`engine/trilhas/uso.json`, vai no commit), toca baixinho e abaixa quando a voz fala. Nunca música comercial.
Voz das animações (escolha do Bruno em 18/12): `config.json → voz_animacao` (Andre, motor MiniMax). O MiniMax TRAVA
em texto longo (sai uma batida repetida e a voz dobra de tamanho), então: `python3 engine/voz_partes.py partes
roteiro.txt` → gere 1 áudio por parte (≤ 170 caracteres; no máx. 6 jobs por vez no Higgsfield) → confira cada uma com
`voz_partes.py checa parte.mp3 "texto"` (regere a que der DEFEITO) → `voz_partes.py junta voz.mp3 p0.mp3 p1.mp3 ...`.
O `pipeline.py prep` já trata a voz (`engine/trata_voz.py`: EQ de locutor, compressor, saturação leve, sala pequena,
ritmo 1,05x e micro-variação de tom — menos "robô"); `RITMO=1.0` desliga a aceleração. Com o 1,05x, escreva
185–200 palavras para a voz final cair em 62–70 s.
