# Análise diária — 29/12/2026 (lida às ~22:15 de Brasília)

Fonte: Buffer `list_posts` (sent, 19–29/12, 186 posts em 2 páginas, includeMetrics) + `list_posts` status error/scheduled
(27–30/12) + `engine/formula.py`. Números calculados em código.

**Idade dos dados:**
- YouTube: lido às 22:36–23:06 UTC (19:36–20:06 de Brasília) → manhã de hoje ~11 h, **tarde de hoje ~2 h** (pouquíssimo).
- Instagram/TikTok: lidos às 16:13–16:57 UTC (13:13–13:57) → manhã de hoje **~4–5 h**, ontem ~28 h (manhã) e ~19 h (tarde).
  **Tarde de hoje no IG/TikTok: sem dado** (lido às 18:24–18:46 UTC, antes ou logo depois do post).
- YouTube segue sem tempo assistido no Buffer.
- **YouTube voltou ao normal:** nenhum post com erro hoje. Os 3 da manhã de 28/12 (Harry Potter, café, Slime) continuam com
  erro de limite diário no Buffer e **não foram republicados**.

## Tabela (27–29/12)

| Data | Turno | Canal | Título | Dur. | look | YT views | YT curt. | IG views | IG curt. | IG compart. | IG tempo | TT views | TT tempo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-27 | 9h | Filmes | Cliff Booth: o final explicado | 64,6 | vintage | 1.261 | 28 | 1.504 | 32 | 0 | 25,0 s | 0 | – |
| 12-27 | 18h | Filmes | Guerreiras do K-Pop: o final | – | neon | **3.235** | 50 | 148 | 5 | 0 | 13,5 s | 0 | – |
| 12-27 | 9h | ImaginaSó | E se um furacão chegasse ao Rio? | 61,3 | vivo | 1.227 | 22 | 651 | 14 | 0 | 18,5 s | 224 | 7,7 s |
| 12-27 | 18h | ImaginaSó | E se o Brasil tivesse um vulcão? | – | quente | 1.109 | 18 | 1.446 | 32 | 0 | 26,5 s | 370 | 10,1 s |
| 12-27 | 9h | Anime | Dandadan: a vovó virou gato | 63,1 | neon | 1.042 | 33 | 1.424 | 87 | 17 | 25,8 s | 84 | 14,2 s |
| 12-27 | 18h | Anime | Diários de uma Apotecária: o segredo | – | quente | 1.457 | 45 | 1.304 | 95 | 23 | 18,9 s | 96 | 10,4 s |
| 12-28 | 9h | Filmes | Harry Potter: o vilão era ele | 62,6 | frio | ERRO | – | **1.124** | 56 | 1 | 18,6 s | 0 | – |
| 12-28 | 18h | Filmes | A Empregada: o segredo do sótão | 62,7 | vintage | 1.054 | 27 | 132 | 6 | 0 | 20,5 s | 0 | – |
| 12-28 | 9h | ImaginaSó | E se o café acabasse? | 61,8 | pastel | ERRO | – | 221 | 4 | 0 | 16,8 s | 340 | 8,7 s |
| 12-28 | 18h | ImaginaSó | E se a internet caísse no Brasil? | 64,1 | vivo | 1.195 | 37 | 164 | 4 | 0 | 21,8 s | 352 | 16,5 s |
| 12-28 | 9h | Anime | Tensei Slime: o homem virou gosma | 65,8 | vivo | ERRO | – | 485 | 30 | 4 | 15,8 s | 50 | 10,9 s |
| 12-28 | 18h | Anime | Chainsaw Man: a garota era uma bomba | 63,8 | neon | 1.342 | 24 | 149 | 6 | 12 | 20,1 s | 76 | 11,3 s |
| 12-29 | 9h | Filmes | Fuga de Alcatraz: eles sumiram | 63,7 | frio | 1.104 | 33 | 187 | 3 | 0 | 16,5 s | 0 | – |
| 12-29 | 18h | Filmes | Superman: a mensagem secreta | 63,0 | vivo | 685 (~2 h) | 29 | sem dado | | | | sem dado | |
| 12-29 | 9h | ImaginaSó | E se um meteoro caísse em SP? | 62,9 | quente | 1.282 | 25 | **35** | 1 | 0 | 16,1 s | 344 | 12,7 s |
| 12-29 | 18h | ImaginaSó | E se um tsunami atingisse o Recife? | **70,3** | frio | 116 (~2 h) | 3 | sem dado | | | | sem dado | |
| 12-29 | 9h | Anime | Dr. Stone: o mundo virou pedra | 64,2 | pastel | 1.191 | 26 | 162 | 9 | 0 | 20,2 s | 57 | 13,0 s |
| 12-29 | 18h | Anime | One Piece: a fruta era de um deus | 62,6 | quente | 332 (~2 h) | 13 | sem dado | | | | sem dado | |

## Padrão (mediana dos últimos 20) e ação do formula.py

| Canal | YT | IG | TT | Ação |
|---|---|---|---|---|
| Filme em Minutos | 1.501 | 466 | 0 | repetir "Cliff Booth: o final explicado" — faltam 2 |
| ImaginaSó | 1.280 | 221 | 381 | repetir "E se o Brasil tivesse um vulcão?" — faltam 3 |
| Studio Anime Flash | 1.378 | 165 | 156 | repetir "Dandadan: a vovó virou gato" — faltam 2 |

## Números que importam

1. **Instagram voltou ao patamar de ~150 nos 3 canais ao mesmo tempo.** Mediana IG por dia de post: 22–25/12 = 148–163;
   **26/12 = 1.377 e 27/12 = 1.364**; 28/12 = 193 (só Harry Potter passou de 1.000); 29/12 manhã = 162 (~5 h).
   Como subiu e caiu nos 3 canais juntos, com temas diferentes, a hipótese mais provável é distribuição da própria
   plataforma (feriado/teste do algoritmo), não o conteúdo. Hipótese, não dá para provar com o Buffer.
2. **A linha de 18 s no IG não basta:** em 28/12, Chainsaw Man (20,1 s), A Empregada (20,5 s) e internet (21,8 s) ficaram
   em 132–164. Contagem 19–28/12: vídeos com ≥ 18 s → 36, mediana 1.303, 23 passaram de 1.000; com < 18 s → 21,
   mediana 148, **nenhum** passou de 1.000. Ou seja: ≥ 18 s continua sendo condição, mas não garante.
3. **Guerreiras do K-Pop virou o MAIOR YouTube de todos (3.235)**, à frente de Ultimato (2.943) e Esqueceram de Mim
   (2.716); 2,2x o padrão do canal (não chega a "acerto" de 3x). No IG foi um dos piores (148, 13,5 s).
4. **YouTube é a base e está estável:** manhã de hoje com ~11 h já em 1.104–1.282 (normal). Mediana YT 21–28/12:
   manhã 1.382, tarde 1.339 → sem diferença de horário. YouTube = 60% das views (84.289 de 139.648 em 66 vídeos, 19–29/12).
5. **Pior do dia: E se um meteoro caísse em SP? no IG = 35 views** (16,1 s) com ~5 h — o menor IG do ImaginaSó no período.
   No TikTok foi normal (344) e no YouTube também (1.282).
6. **Tsunami no Recife saiu com 70,3 s** (regra: 61–65 s). Só 116 views no YouTube com ~2 h; cedo para julgar.
7. **TikTok:** Filme em Minutos 0 views em 19 de 19 posts (19–28/12) — é a conta. ImaginaSó estável em ~340–370;
   Anime caindo: 50–96 nos últimos 5 (era 122–330 em 26/12).
8. **Sequências de acerto:** anime (fórmula Dandadan "X virou Y"): Slime 485 IG (2,9x — quase acerto), Chainsaw 149,
   Dr. Stone 162. Filmes (fórmula Cliff): Harry Potter 1.124 IG (2,4x), Empregada 132, Alcatraz 187.
   ImaginaSó (fórmula vulcão): meteoro 35, tsunami sem dado. Como o IG caiu para todos, a queda não condena as fórmulas.

## Melhor e pior

- **Ontem (28/12):** melhor = **Harry Potter: o vilão era ele** (IG 1.124, 56 curtidas — o único acima de 1.000; no
  YouTube não saiu por erro). Pior = **A Empregada** no IG (132) e **Tensei Slime** no TikTok (50).
  Hipótese do HP: o filme mais conhecido de todos + série nova da HBO em alta; com o IG fraco, só a obra muito famosa passou.
- **Hoje (manhã, ~5 h IG / ~11 h YT):** melhor = **E se um meteoro caísse em SP?** no YouTube (1.282) e no TikTok (344);
  pior = o mesmo meteoro no IG (35). Entre IG/TT, o mais equilibrado foi **Dr. Stone** (YT 1.191, IG 162 com 20,2 s,
  TT 57). Tarde de hoje (Superman, tsunami, One Piece): ~2 h só no YouTube; sem dado no IG/TikTok.
- **Ontem previsto x o que aconteceu:** a análise de 28/12 achou que "IG ≥ 18 s" explicava tudo — não se confirmou (item 2).

## Recomendações (propostas — só viram regra se o Bruno aprovar)

1. **Filmes: puxar do top 1 da Netflix/streaming do momento, mesmo filme "jovem".** K-Pop = 3.235 no YouTube, o maior do
   período inteiro; Harry Potter (obra gigante) foi o único IG > 1.000 ontem. Clássicos/obras de nicho
   (Alcatraz 187 IG, Empregada 132) ficaram no piso. Isso reforça a regra de 24/12 (estreia/sucesso) — a novidade é dar
   peso ao YouTube, que é 60% das views, e não descartar filme só porque o IG foi mal.
2. **Não mudar formato por causa do IG de 28–29/12.** A queda foi nos 3 canais ao mesmo tempo (mediana 1.370 → ~160),
   então seguir as sequências do formula.py (Cliff faltam 2, Dandadan faltam 2, vulcão faltam 3) e julgar só depois.
3. **Trava de duração no fim do render: 61–65 s.** O tsunami saiu com 70,3 s (o mais longo desde 26/12). Proposta: se a
   voz tratada passar de 66 s, cortar uma frase antes das cenas.
4. **YouTube: republicar os 3 vídeos de 28/12 que deram erro** (Harry Potter, café, Slime) — continuam parados no
   Buffer. Pela média do YouTube, são ~3,5 mil views esperando. Melhor fora das 09:00/18:00 (ex.: 13:00) para não bater no
   limite de novo. (Repetida de ontem; ainda não feita.)
5. **TikTok do Filme em Minutos (19/19 zerado):** segue precisando de ação na conta (ver no app se há restrição,
   verificação ou conta privada). Pendente desde 23/12.
