# Análise diária — 30/12/2026 (lida às ~22:10 de Brasília)

Fonte: Buffer `list_posts` (sent, 20–30/12, 195 posts em 2 páginas, includeMetrics) + `list_posts` status error
+ `engine/formula.py`. Números calculados em código. Hoje é o 1º dia do formato **"Descubra qual é"** (filme e anime).

**Idade dos dados (importante):**
- **YouTube: o Buffer não atualiza os números desde 29/12 às 19:36–20:06 de Brasília** (57 de 63 posts com essa data;
  os de hoje foram lidos 5 min depois do post e mostram 0). Hoje **não dá para analisar o YouTube**; a tarde de ontem
  aparece com só ~1,5 h de dados.
- Instagram: lido hoje às 12:13–12:19 → manhã de hoje com **~3 h**; ontem manhã ~27 h, ontem tarde ~18 h.
- TikTok: lido hoje às 17:21–17:48 → manhã de hoje com **~8,5 h**; ontem ~29 h (manhã) e ~20 h (tarde).
- **Tarde de hoje (18:00): sem dado em nenhuma plataforma** (todas lidas antes ou minutos depois do post).
- Os 18 posts de 29–30/12 saíram sem erro. Os 3 do YouTube de 28/12 (Harry Potter, café, Slime) **continuam com erro**.

## Tabela (29–30/12)

| Data | Turno | Canal | Título | Formato | Dur. | look | YT views* | IG views | IG curt. | IG tempo | TT views | TT tempo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-29 | 9h | Filmes | Fuga de Alcatraz: eles sumiram | antigo | 63,7 | frio | 1.104 | 227 | 4 | 16,5 s | 0 | – |
| 12-29 | 18h | Filmes | Superman: a mensagem secreta | antigo | 63,0 | vivo | 685 (~1,5 h) | **1.327** | 50 | 25,2 s | 0 | – |
| 12-29 | 9h | ImaginaSó | E se um meteoro caísse em SP? | E se | 62,9 | quente | 1.282 | 120 | 2 | 15,9 s | 361 | 13,0 s |
| 12-29 | 18h | ImaginaSó | E se um tsunami atingisse o Recife? | E se | 70,3 | frio | 116 (~1,5 h) | **1.292** | 39 | **32,9 s** | 379 | 13,6 s |
| 12-29 | 9h | Anime | Dr. Stone: o mundo virou pedra | antigo | 64,2 | pastel | 1.191 | 165 | 10 | 19,8 s | 62 | 12,6 s |
| 12-29 | 18h | Anime | One Piece: a fruta era de um deus | antigo | 62,6 | quente | 332 (~1,5 h) | 150 | 4 | 23,1 s | 52 | 14,0 s |
| 12-30 | 9h | Filmes | Ele não pode tocar na filha (007) | **descubra** | 63,8 | quente | sem dado | 123 (~3 h) | 2 | 15,9 s | 0 | – |
| 12-30 | 18h | Filmes | A alegria foi expulsa da cabeça (Divertida Mente 2) | **descubra** | 65,1 | pastel | sem dado | sem dado | | | sem dado | |
| 12-30 | 9h | ImaginaSó | E se o ano tivesse 13 meses? | E se | 64,6 | pastel | sem dado | **8** (~3 h, alcance 3) | 1 | 26,1 s | 302 | **22,9 s** |
| 12-30 | 18h | ImaginaSó | E se você ganhasse 1 bilhão? | E se | 62,3 | quente | sem dado | sem dado | | | sem dado | |
| 12-30 | 9h | Anime | Os pais dela viraram porcos (Chihiro) | **descubra** | 61,6 | vivo | sem dado | 74 (~3 h) | 1 | 13,4 s | 89 | 12,1 s |
| 12-30 | 18h | Anime | Nesse prédio, só 1 de 300 sobrevive (Blue Lock) | **descubra** | 65,6 | neon | sem dado | sem dado | | | sem dado | |

\* YouTube parado no Buffer desde 29/12 ~19:36. Comentários e compartilhamentos: 0–3 em todos (IG compartilhamentos = 0 em todos os 9 com dado).

## Padrão (mediana dos últimos 20) e ação do formula.py

| Canal | YT | IG | TT | Ação |
|---|---|---|---|---|
| Filme em Minutos | 1.393 | 458 | 0 | sem acerto recente (Superman 2,9x no IG, quase) |
| ImaginaSó | 1.278 | 198 | 375 | **REPETIR "E se um tsunami atingisse o Recife?" — faltam 5** (IG 6,5x) |
| Studio Anime Flash | 1.344 | 164 | 145 | sem acerto recente |

## Números que importam

1. **Ontem a TARDE ganhou no Instagram:** Superman 1.327 e tsunami 1.292 (os únicos > 1.000 de 29/12); a manhã ficou
   em 120–227. Mas no geral (20–29/12) não há vantagem de horário: YouTube manhã 1.298 x tarde 1.297 (mediana);
   Instagram 11 vídeos > 1.000 de manhã e 11 à tarde; TikTok (sem filmes) manhã 340 x tarde 267.
2. **No Instagram, o tempo médio assistido separa quem passa de 1.000** (20–29/12, 60 vídeos): < 18 s → 23 vídeos,
   mediana 149, **nenhum** > 1.000; 18–22 s → 16, mediana 169, 4 > 1.000; **≥ 22 s → 21, mediana 1.360, 18 > 1.000**.
   Pode ser causa ou efeito (hipótese), mas a linha útil é **22 s**, não 18 s.
3. **ImaginaSó: "E se <fenômeno natural> num lugar do Brasil" é o tipo que mais rende.** Neve no Brasil 1.302, Amazônia
   secasse 1.404, vulcão no Brasil 1.446, 50 graus aqui 1.298, tsunami no Recife 1.292, furacão no Rio 651, meteoro em SP
   120 → **5 de 7 > 1.000 no IG**. Os outros 13 "E se" do canal: só 2 de 13 > 1.000 (Terra inclinada, baleias).
4. **O tsunami tinha 70,3 s e foi o melhor tempo de IG do canal desde 20/12 (32,9 s).** A proposta de ontem de cortar tudo
   acima de 66 s não se sustenta só com esse dado: a história segurou. (Um caso só; hipótese.)
5. **Formato "Descubra qual é" — 1º dia, cedo demais para julgar** (a regra manda 10 vídeos). Primeiros sinais, com ~3 h
   de IG: 007 = 123 (15,9 s), Chihiro = 74 (13,4 s) — ambos abaixo da linha de 22 s. No TikTok (~8,5 h), Chihiro = 89,
   **acima** dos 5 anteriores do anime (50–91). YouTube sem dado.
6. **TikTok:** Filme em Minutos **0 views em 22 de 22 posts** (desde 19/12) — é a conta, não o vídeo. Anime no TikTok caiu
   de 251–366 (25–26/12) para 50–102 (27–30/12). ImaginaSó estável (302–379); "13 meses" teve o melhor tempo do canal no
   TikTok desde 20/12 (22,9 s; os outros 21 vídeos ficaram em 7–16 s).
7. **"E se o ano tivesse 13 meses?" = 8 views no IG com alcance 3 em ~3 h** — o Instagram praticamente não entregou ainda.
   No TikTok foi normal (302). Ver de novo amanhã antes de concluir.

## Melhor e pior

- **Ontem (29/12):** melhor = **E se um tsunami atingisse o Recife?** (IG 1.292 com 32,9 s, 6,5x o padrão = ACERTO;
  TikTok 379, o maior do dia). Junto: **Superman** (IG 1.327, 2,9x; filme nº 1 do streaming). Pior = **E se um meteoro
  caísse em SP?** no IG (120, 15,9 s) e **One Piece** no TikTok (52).
  Hipótese: tsunami e Superman juntam tema muito conhecido + tempo assistido ≥ 22 s; o meteoro, do mesmo tipo do tsunami,
  ficou em 15,9 s — a diferença pode estar no 1º segundo, não no tema.
- **Hoje (só manhã, IG ~3 h / TT ~8,5 h):** melhor = **13 meses** no TikTok (302, 22,9 s); pior = **13 meses** no IG (8).
  Entre os "descubra": 007 IG 123 / TT 0 (conta); Chihiro IG 74 / TT 89. Tarde de hoje sem nenhum dado.

## Recomendações (propostas — só viram regra se o Bruno aprovar)

1. **ImaginaSó: nos próximos 5 vídeos, "E se <fenômeno natural> num lugar do Brasil"** (o formula.py já manda repetir o
   tsunami; 5 de 7 desse tipo passaram de 1.000 no IG contra 2 de 13 dos outros). Ideias do mesmo tipo: terremoto em BH,
   deserto no Sul, enchente em SP, eclipse total no Nordeste, rio Amazonas secar de vez.
2. **Meta de tempo no IG = 22 s** (não 18 s): ≥ 22 s → 18 de 21 vídeos passaram de 1.000; < 18 s → 0 de 23. Para os
   "descubra", que começaram em 13–16 s, testar segurar o meio com uma pista nova a cada ~5 s ("primeira pista...",
   "segunda pista...") e um contador de pistas na tela.
3. **Filmes "descubra": só obra que uma família inteira reconhece** (top do streaming, animação, franquia gigante).
   Superman (top 1 do streaming) fez 1.327 no IG; Alcatraz 227 e 007 123 (~3 h). Divertida Mente 2 da tarde de hoje vai
   nessa linha — conferir amanhã.
4. **Duração: manter 61–65 s como alvo, mas aceitar até ~70 s quando a história segura** (tsunami: 70,3 s e 32,9 s de
   tempo no IG). Retiro a proposta de ontem de cortar tudo acima de 66 s.
5. **Pendências que dependem do Bruno:** (a) **YouTube sem atualização no Buffer há ~26 h** — se continuar amanhã, a
   análise fica sem a plataforma que é 60% das views (79.366 de 132.739 em 60 vídeos, 20–29/12); (b) TikTok do Filme em
   Minutos zerado 22/22 — ver restrição/verificação no app; (c) os 3 do YouTube de 28/12 seguem com erro no Buffer.
   Obs.: eles são do formato antigo (com o nome da obra).
