# Análise diária — 24/12/2026 (lida às ~22:15 de Brasília)

Fonte: Buffer `list_posts` (sent, 18–24/12, 108 posts, includeMetrics) + `engine/formula.py`. Números calculados em código.

**Atenção com os dados:**
- **YouTube no Buffer está parado desde 23/12 ~18:47** (metricsUpdatedAt 23/12 21:47Z). Os YouTube de 23/12 tarde (1, 8, 163) e de 24/12 (0) marcados com * NÃO são reais — falta atualização. Instagram e TikTok foram atualizados hoje 18:12–18:52.
- Vídeos da **tarde de hoje**: as métricas de IG/TikTok foram lidas 12–52 min depois do post (não ~4 h) → quase zero, não dá para julgar.
- Vídeos da **manhã de hoje**: ~9–10 h no ar. Ontem: ~22–31 h.

## Tabela (22–24/12)

| Data | Turno | Canal | Título | Dur. | YT views | YT curt. | IG views | IG curt. | IG tempo | TT views | TT curt. | TT tempo | coment. (total) | compart. (IG+TT) | look |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-22 | 18h | Studio Anime Flash | Code Geass: o final resumido | 67.0 s | 1247 | 31 | 139 | 5 | 14.1 s | 638 | 71 | 19.4 s | 5 | 4 | - |
| 12-22 | 9h | Studio Anime Flash | Fullmetal Alchemist resumido | 64.7 s | 1514 | 38 | 161 | 8 | 23.0 s | 156 | 15 | 11.4 s | 0 | 1 | - |
| 12-22 | 18h | ImaginaSó | E se fizesse 50 graus aqui? | 61.8 s | 1268 | 32 | 1294 | 53 | 22.9 s | 458 | 20 | 10.7 s | 0 | 2 | - |
| 12-22 | 9h | ImaginaSó | E se nada quebrasse? | 65.8 s | 1284 | 28 | 142 | 4 | 20.1 s | 438 | 21 | 16.4 s | 0 | 0 | - |
| 12-22 | 18h | Filme em Minutos | Clube da Luta resumido | 64.5 s | 1147 | 29 | 132 | 1 | 13.7 s | 0 | 0 | 0.0 s | 1 | 0 | - |
| 12-22 | 9h | Filme em Minutos | O Grande Truque resumido | 66.1 s | 1216 | 37 | 151 | 4 | 14.6 s | 0 | 0 | 0.0 s | 0 | 0 | - |
| 12-23 | 18h | Studio Anime Flash | Solo Leveling: do pior ao mais forte | 66.5 s | 1* | 0 | 141 | 10 | 15.0 s | 136 | 11 | 9.8 s | 1 | 0 | - |
| 12-23 | 9h | Studio Anime Flash | Jujutsu Kaisen resumido: o dedo maldito | 65.6 s | 1450 | 27 | 139 | 2 | 14.3 s | 114 | 6 | 11.4 s | 2 | 0 | - |
| 12-23 | 18h | ImaginaSó | E se você morasse em Marte? | 62.1 s | 8* | 0 | 172 | 3 | 20.2 s | 384 | 7 | 14.6 s | 0 | 0 | - |
| 12-23 | 9h | ImaginaSó | Por que a ceia de Natal dá sono? | 64.2 s | 1263 | 40 | 163 | 2 | 11.5 s | 498 | 42 | 12.8 s | 0 | 0 | - |
| 12-23 | 18h | Filme em Minutos | Esqueceram de Mim: o vizinho da pá | 64.0 s | 163* | 3 | 128 | 2 | 13.2 s | 0 | 0 | 0.0 s | 0 | 0 | - |
| 12-23 | 9h | Filme em Minutos | Gremlins: o presente de Natal maldito | 64.0 s | 1276 | 26 | 464 | 12 | 19.3 s | 0 | 0 | 0.0 s | 0 | 0 | - |
| 12-24 | 18h | Studio Anime Flash | Kaiju Nº 8: a reviravolta #anime | 62.5 s | 0* | 0 | 0 | 0 | 0.0 s | 33 | 0 | 6.3 s | 0 | 0 | neon |
| 12-24 | 9h | Studio Anime Flash | Dragon Ball Z: o pai desiste #anime | 64.1 s | 0* | 0 | 162 | 5 | 17.4 s | 139 | 11 | 12.0 s | 1 | 0 | vivo |
| 12-24 | 18h | ImaginaSó | E se a Terra tivesse anel? #ciencia | 62.0 s | 0* | 0 | 0 | 0 | 0.0 s | 9 | 1 | 16.8 s | 0 | 0 | pastel |
| 12-24 | 9h | ImaginaSó | E se a Terra parasse de girar? #ciencia | 64.9 s | 0* | 0 | 152 | 2 | 20.4 s | 180 | 6 | 17.2 s | 0 | 0 | frio |
| 12-24 | 18h | Filme em Minutos | Jurado Nº 2: o final #clinteastwood | 63.4 s | 0* | 0 | 0 | 0 | 0.0 s | 0 | 0 | 0.0 s | 0 | 0 | noir |
| 12-24 | 9h | Filme em Minutos | Top Gun Maverick: o caça roubado #topgun | 63.1 s | 0* | 0 | 212 | 4 | 20.3 s | 0 | 0 | 0.0 s | 0 | 0 | quente |

(* = YouTube sem atualização no Buffer. Tempo = tempo médio assistido.)

## Padrão do canal (mediana dos últimos 20, formula.py) e ação

| Canal | YT | IG | TT | Ação do formula.py |
|---|---|---|---|---|
| Filme em Minutos | 1.246 | 880 | 0 | sem acerto recente → formato do canal + temas que renderam |
| ImaginaSó | 1.282 | 494 | 408 | sem acerto recente (últimos: Terra inclinada 20/12, Papai Noel 19/12) |
| Studio Anime Flash | 1.482 | 166 | 156 | **repetir a fórmula de Code Geass (22/12, TikTok 638 = 4,1x) — faltam 3 vídeos** |

## Manhã x tarde (20–23/12, mediana de views; YT só até 22/12)

| Canal | YT manhã / tarde | IG manhã / tarde | TT manhã / tarde | IG tempo manhã / tarde |
|---|---|---|---|---|
| Filme em Minutos | 1.216 / 1.147 | 978 / 132 | 0 / 0 | 22,0 / 15,0 s |
| ImaginaSó | 1.284 / 1.268 | 428 / 733 | 468 / 383 | 23,3 / 22,0 s |
| Studio Anime Flash | 1.514 / 1.247 | 161 / 156 | 242 / 151 | 19,4 / 18,0 s |

Amostra pequena (4 por turno); só o Instagram do Filme em Minutos tem diferença grande.

## O que os números mostram

1. **Instagram é "tudo ou nada"**: ou trava em 128–172 views (alcance ~110–140), ou passa de 1.200. De 18 a 21/12, **11 de 15** vídeos passaram de 600; de 22 a 23/12, **1 de 12** (50 graus, 1.294) e Gremlins chegou a 464; hoje de manhã 0 de 3 (152–212 com ~10 h). Nada mudou no motor em 22/12 (conferi o git: só cenários/personagens novos). Causa desconhecida — hipóteses: tema (clássicos e animes menos leves no dia 22–23) ou distribuição da conta.
2. **Filmes — franquia grande ganha de longe no IG**: Marvel/Duna (Thunderbolts, Duna 2, Doutor Destino, Duna 3, Ultimato) = **5 de 5 entre 1.296 e 1.565**; os outros 6 (Duro de Matar, Grande Truque, Clube da Luta, Gremlins, Esqueceram de Mim, Top Gun) = 128–464. (Parte disso pode ser a queda geral do IG depois de 21/12.)
3. **TikTok do Filme em Minutos: 0 views em 16 de 16 posts (18–24/12)**, inclusive Top Gun hoje. Os outros 2 canais têm 100–3.282 no TikTok → é a conta, não o vídeo.
4. **YouTube fica numa faixa de 1.150–1.550** na maioria dos vídeos (zona onde o grupo de teste arrasta). Só 4 passaram de 2.100 (Thunderbolts 2.524, dinossauros 2.385, Ultimato 2.348, One Punch Man 2.172).
5. **Retenção** continua baixa: TikTok 10–19 s, IG 11–23 s de ~63 s. As regras dos primeiros 5 s (24/12) começaram hoje — ainda sem dado para julgar.

## Melhor e pior

- **Hoje (manhã, ~10 h):** melhor em relação ao padrão = **Dragon Ball Z: o pai desiste** (IG 162 = 0,98x; TT 139 = 0,89x). Pior = **Top Gun Maverick** (IG 212 = 0,24x; TT 0). Hipótese: Top Gun é sucesso de 2022, não estreia de cinema; e o IG de filmes está travado desde 22/12.
- **Ontem (23/12):** melhor = **Por que a ceia de Natal dá sono?** (TT 498 = 1,22x, 42 curtidas; YT 1.263) e **Gremlins** no IG (464, o único do dia acima de 200). Pior = **Esqueceram de Mim: o vizinho da pá** (IG 128, TT 0) e **Solo Leveling** (IG 141, TT 136, 9,8 s de tempo no TikTok).

## Recomendações (propostas — só viram regra se o Bruno aprovar)

1. **TikTok do Filme em Minutos (0 em 16/16):** abrir o app nessa conta e ver "Status da conta"/avisos, se a conta está privada ou os vídeos como "Somente eu". Se não achar nada, testar 1 post manual pelo app.
2. **Filmes: próximos 5 vídeos só de franquia grande** (Marvel, Duna e afins, em cartaz ou recém-lançados no streaming) — 5/5 dessas passaram de 1.290 no IG contra 0/6 das outras.
3. **Anime: seguir a fórmula de Code Geass nos próximos 3** (TikTok 638 = 4,1x): 1ª frase = o herói faz algo terrível de propósito / vira o vilão no final, anime popular (conferir o histórico para não repetir).
4. **Instagram travado (11/15 → 1/12):** teste de 3 dias só no post da tarde do IG, sem mexer no resto — publicar às 12:00 em vez de 18:00 (no Filme em Minutos o IG da tarde rendeu 132 contra 978 de manhã). Se continuar em ~150, o problema não é horário.
5. **YouTube parado no Buffer desde 23/12:** conferir no YouTube Studio se os Shorts de 23 e 24/12 estão públicos e, se o Buffer seguir sem atualizar amanhã, reconectar os canais do YouTube no Buffer (sem isso o Medir e o formula.py usam número velho).
