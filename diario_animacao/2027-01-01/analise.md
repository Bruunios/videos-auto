# Análise diária — 01/01/2027 (lida às ~22:15 de Brasília)

Fonte: Buffer `list_posts` (sent, 22/12–01/01, 195 posts em 2 páginas, includeMetrics) + `get_post` de conferência +
`engine/formula.py`. Números calculados em código (`rows.json` no scratchpad da sessão).

**Idade dos dados (o Buffer atualiza 1x por dia):**
- **Hoje, manhã (09:00):** Instagram lido ~1,2 h depois do post, TikTok ~2 h, YouTube 5 min (0). Sinal bem fraco.
- **Hoje, tarde (18:00):** sem dado nenhum (a leitura do Buffer foi ANTES do post; YouTube lido minutos depois = 0).
- **Ontem (31/12):** manhã com ~23–26 h, tarde com ~14–17 h.

## Tabela (31/12 e 01/01)

| Data | Turno | Canal | Título (obra interna) | Dur. | look | YT | IG | IG curt. | IG tempo | TT | TT tempo | Coment. (3 plat.) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-31 | 9h | Filmes | Ela vira monstro toda noite (Shrek) | 62,0 | vivo | 1.175 | 161 | 3 | 11,4 s | 0 | – | 4 |
| 12-31 | 18h | Filmes | O vilão vence no final (Guerra Infinita) | 65,0 | frio | 1.248 | **405** | 10 | 18,6 s | 0 | – | 2 |
| 12-31 | 9h | ImaginaSó | E se um terremoto atingisse SP? | 65,3 | frio | 1.069 | 197 | 2 | 19,1 s | 226 | 11,8 s | 0 |
| 12-31 | 18h | ImaginaSó | E se caísse raio na virada? | 61,7 | neon | 995 | 208 | 3 | 12,9 s | 153 | **27,4 s** | 0 |
| 12-31 | 9h | Anime | Só ele nasceu sem poder (My Hero Academia) | 63,7 | quente | 1.093 | **1.316** | 56 | 21,5 s | 119 | 13,6 s | **13** |
| 12-31 | 18h | Anime | Nesse jogo, morrer é de verdade (SAO) | 65,8 | vivo | 1.116 | 150 | 7 | 18,8 s | 107 | 10,9 s | 1 |
| 01-01 | 9h | Filmes | Nessa ilha, ele não mata dragões (Como Treinar o Seu Dragão) | 61,6 | quente | 0* | 229 (~1 h) | 4 | 12,3 s | 0 | – | 0 |
| 01-01 | 18h | Filmes | Nessa ilha, ela adotou um alien (Lilo & Stitch) | 62,7 | pastel | sem dado | sem dado | | | | | |
| 01-01 | 9h | ImaginaSó | E se um tornado atingisse Curitiba? | 63,9 | vivo | 0* | 46 (~1 h) | 1 | 9,5 s | 26 (~2 h) | 5,6 s | 0 |
| 01-01 | 18h | ImaginaSó | E se gafanhotos cobrissem o céu? | 66,1 | quente | sem dado | sem dado | | | | | |
| 01-01 | 9h | Anime | Nesse reino, só ele não tem magia (Black Clover) | 61,3 | vintage | 0* | 143 (~1 h) | 5 | 17,9 s | 34 (~2 h) | 13,8 s | 1 |
| 01-01 | 18h | Anime | Nessa escola, o menor quer voar (Haikyuu!!) | 63,0 | vivo | sem dado | sem dado | | | | | |

\* YouTube lido 5 min depois do post. Compartilhamentos: 0–4 (Guerra Infinita 4 no IG). Não dá para julgar os vídeos de hoje:
a leitura de amanhã cedo é a que conta.

## Padrão (mediana dos últimos 20) e ação do formula.py (gravado em `formula.json`)

| Canal | YT | IG | TT | Ação |
|---|---|---|---|---|
| Filme em Minutos | 1.390 | 194 | 0 | REPETIR "Superman: a mensagem secreta" — falta 1 (formato antigo; DESCUBRA vale acima) |
| ImaginaSó | 1.259 | 185 | 366 | REPETIR "E se um tsunami atingisse o Recife?" — falta 1 (o gafanhotos de hoje fecha) |
| Studio Anime Flash | 1.342 | 158,5 | 122 | **REPETIR "Só ele nasceu sem poder" (MHA: IG 1.316 = 8,3x, ACERTO confirmado)** — faltam 4 |

## "Descubra qual é" x formato antigo (22–31/12, vídeos com ≥ 14 h)

| Canal | Formato | Vídeos | YT mediana | IG mediana | IG tempo | TT mediana | IG > 1.000 | Coment. mediana |
|---|---|---|---|---|---|---|---|---|
| Filmes | antigo | 16 | 1.472 | 338 | 18,3 s | 0 | 6 | 0 |
| Filmes | descubra | 4 | 1.278 | 154 | 13,6 s | 0 | 0 | 2 |
| Anime | antigo | 16 | 1.376 | 158 | 19,2 s | 132 | 4 | 3 |
| Anime | descubra | 4 | 1.114 | 160 | 16,9 s | 113 | 1 (MHA) | 4 |

(o YouTube dos "descubra" tem 14–48 h contra 60+ h dos antigos; mas o YouTube quase para de crescer depois do 1º dia:
007 1.277 → 1.307, Chihiro 1.271 → 1.287 de ontem para hoje.)

## Instagram: tudo ou nada

Os 60 Reels de 22–31/12 se dividem em dois grupos: **44 ficaram entre 88 e 651** e **16 foram para 1.125–1.514**. Quase nada
no meio. O que separa os dois é o tempo médio assistido:

| IG tempo médio | Vídeos | Mediana IG | > 1.000 |
|---|---|---|---|
| < 15 s | 16 | 144 | 0 |
| 15–18 s | 10 | 167 | 0 |
| 18–22 s | 20 | 170 | 5 |
| **≥ 22 s** | 14 | **1.338** | **11** |

**Desde 30/12, só 1 de 12 vídeos passou de 1.000 no IG (MHA); de 22 a 29/12 foram 15 de 48 (31%).** A queda pega também o
ImaginaSó, que não mudou de formato (277, 88, 197, 208). Então o "descubra" não explica tudo. Hipóteses: público diferente na
semana do réveillon e/ou temas mais fracos; não dá para separar com estes dados.

## Números que importam

1. **Anime: MHA fechou 1.316 no IG (8,3x o padrão), 56 curtidas e 13 comentários**, o vídeo mais comentado dos 10 dias. É o
   1º acerto do "descubra". Os próximos 4 do anime repetem a fórmula (Black Clover e Haikyuu de hoje já repetem). Black Clover:
   143 no IG com ~1 h e 17,9 s de tempo médio; MHA tinha 922 com ~2 h. Cedo para comparar.
2. **Filmes "descubra": Guerra Infinita = 405 no IG (2,1x) com 18,6 s**, o melhor dos 5 filmes "descubra". Os outros ficaram
   em 145–161 com 11,4–13,8 s. Dragões de hoje: 229 com ~1 h, mas 12,3 s de tempo médio (perfil dos que travaram). Hipótese:
   super-herói/franquia gigante segura mais que animação e clássico.
3. **ImaginaSó: a sequência do tsunami não rendeu outro acerto**: terremoto 197, raio 208, tornado 46 com ~1 h (9,5 s no IG,
   5,6 s no TikTok, os piores tempos do dia). Antes, os desastres no Brasil foram de 120 (meteoro) a 1.446 (vulcão).
   O gafanhotos de hoje fecha os 5.
4. **TikTok:** o "raio na virada" teve o **maior tempo médio do canal no TikTok (27,4 s)**, mas só 153 views. O "1 bilhão"
   continua **0 com ~41 h**. Filme em Minutos: **0 em 22 de 22** posts do TikTok.
5. **YouTube estável e sem picos:** 54 dos 57 vídeos com número no YouTube ficaram entre 995 e 1.808. Só 3 passaram de 2.900: K-Pop (3.493), 13 meses
   (3.048) e Esqueceram de Mim (2.994), os três ligados à data ou ao assunto da semana. Total em 10 dias: YT 80,6 mil,
   IG 30,2 mil, TT 9,9 mil.
6. **Manhã x tarde (22–31/12, medianas):** Filmes IG 338 x 148 (YT 1.323 x 1.396); Anime IG 166 x 153; ImaginaSó IG 210 x 170,
   TT 350 x 368. Acertos no IG: 3/3, 3/2, 2/3. **Nenhuma vantagem clara de horário**: segue o que o VIRALIZAR já diz.

## Melhor e pior

- **Ontem (31/12):** melhor = **Só ele nasceu sem poder** (MHA; IG 1.316 / 21,5 s / 13 comentários). Pior = **E se caísse raio
  na virada?** (menor YouTube do dia, 995; TT 153 = 0,4x; IG 208 com 12,9 s), apesar de prender bem quem ficou no TikTok.
  Hipótese: tema preso à noite da virada, que perdeu o sentido no dia seguinte.
- **Hoje (só ~1 h de IG):** na frente = **Nessa ilha, ele não mata dragões** (IG 229). Atrás = **E se um tornado atingisse
  Curitiba?** (IG 46, 9,5 s; TT 26, 5,6 s). Os 3 da tarde ainda não têm número.

## Recomendações (propostas, só viram regra se o Bruno aprovar)

1. **Anime: seguir a fórmula do MHA nos 4 próximos, só com os shōnen mais conhecidos que ainda não saíram** e premissa do tipo
   "nesse mundo todo mundo tem X, menos ele" (MHA 1.316 e 13 comentários, contra 125–169 de Chihiro, Blue Lock e SAO).
2. **Filmes: data para decidir o "descubra".** No ritmo de 2 por dia, o 10º filme "descubra" sai em 03/01 à tarde. Proposta: na
   análise de 04/01, se a mediana do IG seguir abaixo de 200 e o tempo abaixo de 15 s (hoje 154 e 13,6 s, contra 338 e 18,3 s
   do formato antigo), o Bruno decide se volta ao antigo só nos filmes. Até lá, priorizar super-herói e franquias gigantes
   (Guerra Infinita 405 / 18,6 s foi o melhor).
3. **ImaginaSó: encerrar os desastres no Brasil depois do gafanhotos** (terremoto 197, raio 208, tornado 46 depois do acerto do
   tsunami) e testar o tipo "dia a dia/calendário" na próxima sequência. 13 meses deu 3.048 no YouTube, o maior do canal.
   Já foi proposto ontem; agora a sequência do tsunami acabou e é a hora.
4. **Instagram (novo): testar "Trial Reel" em 1 canal por 3 dias.** O Buffer aceita `trialReelGraduationStrategy: "automatic"`:
   o Reel aparece primeiro para quem não segue e vai para os seguidores só se render. 44 de 60 Reels travaram entre 88 e 651, e
   só os com ≥ 22 s de tempo médio escapam (11 de 14). Risco: a publicação falha se a conta não tiver o mínimo de seguidores que
   o Instagram exige. Sugiro testar no ImaginaSó.
5. **TikTok do Filme em Minutos: 22 de 22 posts com 0 views.** Precisa o Bruno abrir o app e ver se a conta está restrita ou se
   os posts estão "em análise". Se estiver, pausar os posts de filmes no TikTok até resolver. O "1 bilhão" do ImaginaSó (0 com
   41 h) também vale olhar.
