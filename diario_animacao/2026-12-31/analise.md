# Análise diária — 31/12/2026 (lida às ~22:15 de Brasília)

Fonte: Buffer `list_posts` (sent, 21–31/12, 195 posts em 2 páginas, includeMetrics) + `get_post` nos IG da tarde de hoje
+ `engine/formula.py`. Números calculados em código (`rows.json` no scratchpad da sessão).

**Idade dos dados:**
- **YouTube voltou a atualizar**: lido hoje ~01:47–02:17 → 30/12 manhã com ~17 h, 30/12 tarde com ~8 h. Hoje: 0 (lido minutos após o post).
- Instagram: lido hoje ~11:13–11:19 → **manhã de hoje com ~2 h** (!), 30/12 manhã ~26 h, 30/12 tarde ~17 h.
- TikTok: lido hoje ~11:41–12:06 → manhã de hoje com ~3 h; 30/12 com ~27 h (manhã) e ~18 h (tarde).
- **Tarde de hoje (18:00): sem dado** (IG enviado, mas ainda sem métrica; TT/YT lidos ~1 h ou minutos depois, 0).

## Tabela (30–31/12)

| Data | Turno | Canal | Título (obra interna) | Formato | Dur. | look | YT views | IG views | IG curt. | IG tempo | TT views | TT tempo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-30 | 9h | Filmes | Ele não pode tocar na filha (007) | descubra | 63,8 | quente | 1.277 | 148 | 2 | 13,8 s | 0 | – |
| 12-30 | 18h | Filmes | A alegria foi expulsa da cabeça (Divertida Mente 2) | descubra | 65,1 | pastel | 1.274 | 143 | 1 | 13,6 s | 0 | – |
| 12-30 | 9h | ImaginaSó | E se o ano tivesse 13 meses? | E se | 64,6 | pastel | **3.010** | 277 | 13 | **25,7 s** | 313 | **23,0 s** |
| 12-30 | 18h | ImaginaSó | E se você ganhasse 1 bilhão? | E se | 62,3 | quente | 904 | 75 | 2 | 18,0 s | **0** | – |
| 12-30 | 9h | Anime | Os pais dela viraram porcos (Chihiro) | descubra | 61,6 | vivo | 1.271 | 125 | 2 | 14,8 s | 101 | 11,1 s |
| 12-30 | 18h | Anime | Nesse prédio, só 1 de 300 sobrevive (Blue Lock) | descubra | 65,6 | neon | 1.093 | 150 | 5 | 15,1 s | 99 | 14,2 s |
| 12-31 | 9h | Filmes | Ela vira monstro toda noite (Shrek) | descubra | 62,0 | vivo | 0* | 153 (~2 h) | 3 | **11,8 s** | 0 | – |
| 12-31 | 18h | Filmes | O vilão vence no final (Guerra Infinita) | descubra | 65,0 | frio | 0* | sem dado | | | 0* | |
| 12-31 | 9h | ImaginaSó | E se um terremoto atingisse SP? | E se | 65,3 | frio | 0* | 168 (~2 h) | 2 | 19,7 s | 45 (~3 h) | 14,9 s |
| 12-31 | 18h | ImaginaSó | E se caísse raio na virada? | E se | 61,7 | neon | 0* | sem dado | | | 0* | |
| 12-31 | 9h | Anime | Só ele nasceu sem poder (My Hero Academia) | descubra | 63,7 | quente | 0* | **922 (~2 h)** | 44 | 20,8 s | 53 (~3 h) | 12,0 s |
| 12-31 | 18h | Anime | Nesse jogo, morrer é de verdade (SAO) | descubra | 65,8 | vivo | 0* | sem dado | | | 0* | |

\* lido minutos/~1 h depois do post. Comentários 0–8 (MHA 8 no IG, o maior); compartilhamentos 0 em todos.

## Padrão (mediana dos últimos 20) e ação do formula.py

| Canal | YT | IG | TT | Ação |
|---|---|---|---|---|
| Filme em Minutos | 1.468 | 338 | 0 | REPETIR "Superman: a mensagem secreta" (faltam 3) — mas era formato antigo com nome; DESCUBRA QUAL É vale acima |
| ImaginaSó | 1.278 | 198 | 371 | REPETIR "E se um tsunami atingisse o Recife?" — faltam 3 |
| Studio Anime Flash | 1.342 | 158,5 | 131,5 | sem acerto recente (MHA de hoje ainda não entra: 922 no IG = 5,8x o padrão com ~2 h) |

## "Descubra qual é" x formato antigo (21–30/12; + manhã de 31/12 à parte)

| Canal | Formato | Vídeos | YT mediana | IG mediana | IG tempo | > 1.000 no IG |
|---|---|---|---|---|---|---|
| Filmes | antigo | 18 | 1.551 | 458 | 18,6 s | 8 |
| Filmes | descubra | 2 (+Shrek 153) | 1.276 (~8–17 h) | 146 | 13,7 s (Shrek 11,8) | 0 |
| Anime | antigo | 18 | 1.374 | 164 | 19,7 s | 6 |
| Anime | descubra | 2 (+MHA 922) | 1.182 (~8–17 h) | 138 | 15,0 s (MHA 20,8) | 0 (MHA a caminho) |

IG por tempo médio (21–30/12, 60 vídeos): < 18 s → 25 vídeos, mediana 148, 0 > 1.000; 18–22 s → 15, mediana 167, 4 > 1.000;
**≥ 22 s → 20, mediana 1.348, 16 > 1.000.**

## Números que importam

1. **Filme em Minutos "descubra" travou no Instagram: 143, 148, 153** (exatamente a faixa 130–160) com tempo 11,8–13,8 s,
   contra mediana 458 / 18,6 s no formato antigo. YouTube 1.274–1.277 com ~8–17 h (antigo: mediana 1.551, já maduros —
   comparação injusta, hipótese). São 4 vídeos; a regra manda esperar 10.
2. **Anime: My Hero Academia = 922 no IG em ~2 h, 44 curtidas, 8 comentários, 20,8 s** — o melhor "descubra" até agora e
   o maior IG do canal desde Slime (28/12). Chihiro 125 e Blue Lock 150 ficaram no piso. Hipótese: shōnen super conhecido +
   premissa entendida em 1 s ("só ele nasceu sem poder").
3. **ImaginaSó "13 meses" = 3.010 no YouTube (2,35x, maior do canal nos 10 dias)**, 25,7 s no IG e 23,0 s no TikTok (o melhor
   tempo do canal no TikTok). Tema de dia a dia/calendário, ligado à virada do ano.
4. **TikTok: ImaginaSó "1 bilhão" = 0 views com ~18 h** — primeiro zero do canal no TikTok (os outros 39 deram 45–480). Hipótese:
   tema de dinheiro/loteria (#megadavirada) segurado pela moderação. O "raios" de hoje ainda não tem dado. Filme em Minutos
   continua **0 em 20 de 20** posts do TikTok (conta).
5. **Manhã x tarde (30/12):** IG 148/143 (filmes), 277/75 (ImaginaSó), 125/150 (anime); YT 1.277/1.274, 3.010/904, 1.271/1.093.
   Sem vantagem da tarde hoje (ontem a tarde ganhou com Superman e tsunami) — o tema pesa mais que o horário.
6. **Terremoto em SP** (mesmo tipo do tsunami, pedido pelo formula.py): IG 168 / 19,7 s com ~2 h, TT 45 com ~3 h — cedo demais.

## Melhor e pior

- **Ontem (30/12):** melhor = **E se o ano tivesse 13 meses?** (YT 3.010, IG 277 com 25,7 s, TT 313 com 23,0 s).
  Pior = **E se você ganhasse 1 bilhão?** (TT 0, IG 75, YT 904).
- **Hoje (manhã, ~2–3 h):** melhor = **Só ele nasceu sem poder** (IG 922, 20,8 s). Pior = **Ela vira monstro toda noite**
  (Shrek: IG 153 com 11,8 s, o menor tempo do dia; TT 0 pela conta). Hipótese: o público sai antes das pistas claras; clássico
  de 2001 (as regras já dizem que clássico antigo rende menos).

## Recomendações (propostas — só viram regra se o Bruno aprovar)

1. **Anime: se MHA fechar ≥ 3x amanhã (IG ≥ ~475), os próximos 5 repetem a fórmula dele:** shōnen muito popular + premissa
   "só ele..."/"nesse mundo todos X, menos ele" no quadro 0 (922 em 2 h x 125–150 dos outros "descubra").
2. **Filmes "descubra": dar ao público um motivo para ficar nos primeiros 15 s** — tempo no IG 11,8–13,8 s x 18,6 s do antigo;
   ≥ 22 s é onde o IG passa de 1.000 (16 de 20). Proposta: contador de pistas na tela ("PISTA 1/5"... sem mudar o formato),
   e só blockbuster recente/top do streaming (Shrek, clássico, teve o pior tempo: 11,8 s).
3. **ImaginaSó: seguir o formula.py (fenômeno natural no Brasil, faltam 3) e, na outra rodada, testar "E se <calendário/dia a dia>
   mudasse?"** — 13 meses deu 3.010 no YT e o melhor tempo do canal no TikTok (23,0 s).
4. **Evitar tema de dinheiro/loteria no ImaginaSó até entender o zero do "1 bilhão" no TikTok** — e o Bruno dar uma olhada no
   app do TikTok se esse post está "em análise"/restrito. TikTok do Filme em Minutos: 20/20 zerados, precisa checar a conta.
5. **formula.py x DESCUBRA:** o script manda repetir "Superman" (formato antigo, com nome). Proposta: as rodadas repetem só o
   tipo de tema (filme nº 1 do streaming/estreia) dentro do "descubra". Bruno decide.
