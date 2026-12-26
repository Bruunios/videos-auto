# Análise diária — 25/12/2026 (lida às ~22:15 de Brasília)

Fonte: Buffer `list_posts` (sent, 20–25/12, 126 posts em 2 páginas, includeMetrics) + `engine/formula.py`. Números calculados em código.
(Corrigi um erro no `formula.py`: quebrava com post sem métricas — `metrics: null`.)

**Atenção com os dados:**
- **YouTube voltou a atualizar no Buffer** (última leitura 25/12 ~23:00 do dia 24 = 02:01Z). Os YouTube de 24/12 têm só ~8–17 h; os de HOJE ainda estão 0 (não atualizou). Tempo assistido do YouTube segue indisponível.
- **Vídeos da TARDE de hoje (18:00): sem nenhum dado** — o Buffer leu IG/TikTok às 15:39, antes do post. Não dá para julgar.
- Vídeos da **manhã de hoje**: IG/TikTok com ~11 h no ar. Ontem: ~26–35 h (manhã) e ~17–26 h (tarde) em IG/TikTok.

## Tabela (23–25/12)

| Data | Turno | Canal | Título | Dur. | YT views | IG views | IG curt. | IG tempo | TT views | TT curt. | TT tempo | look |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-23 | 9h | Filmes | Gremlins: o presente de Natal maldito | 64.0 | 1472 | 466 | 12 | 19.2 s | 0 | 0 | – | – |
| 12-23 | 18h | Filmes | Esqueceram de Mim: o vizinho da pá | 64.0 | 1867 | 130 | 2 | 13.1 s | 0 | 0 | – | – |
| 12-23 | 9h | ImaginaSó | Por que a ceia de Natal dá sono? | 64.2 | 1299 | 163 | 2 | 11.5 s | 498 | 42 | 12.8 s | – |
| 12-23 | 18h | ImaginaSó | E se você morasse em Marte? | 62.1 | 1180 | 172 | 3 | 20.2 s | 384 | 7 | 14.6 s | – |
| 12-23 | 9h | Anime | Jujutsu Kaisen resumido | 65.6 | 1696 | 139 | 2 | 14.3 s | 114 | 6 | 11.3 s | – |
| 12-23 | 18h | Anime | Solo Leveling: do pior ao mais forte | 66.5 | 1225 | 141 | 10 | 15.0 s | 136 | 11 | 9.8 s | – |
| 12-24 | 9h | Filmes | Top Gun Maverick: o caça roubado | 63.1 | 1142 | 449 | 14 | 17.9 s | 0 | 0 | – | quente |
| 12-24 | 18h | Filmes | **Jurado Nº 2: o final** | 63.4 | 771 | **1341** | 38 | **32.6 s** | 0 | 0 | – | noir |
| 12-24 | 9h | ImaginaSó | E se a Terra parasse de girar? | 64.9 | 1237 | 156 | 2 | 20.0 s | 384 | 11 | 14.5 s | frio |
| 12-24 | 18h | ImaginaSó | E se a Terra tivesse anel? | 62.0 | 1257 | 133 | 3 | 9.8 s | 363 | 17 | 11.6 s | pastel |
| 12-24 | 9h | Anime | Dragon Ball Z: o pai desiste | 64.1 | 1355 | 163 | 5 | 17.3 s | 143 | 11 | 12.0 s | vivo |
| 12-24 | 18h | Anime | Kaiju Nº 8: a reviravolta | 62.5 | 921 | 139 | 2 | 11.9 s | 157 | 3 | 7.1 s | neon |
| 12-25 | 9h | Filmes | O Grinch: o Natal roubado | 66.1 | 0* | 148 | 1 | 17.8 s | 0 | 0 | – | quente |
| 12-25 | 9h | ImaginaSó | **E se nevasse no Brasil?** | 63.9 | 0* | **1290** | 47 | 24.2 s | 390 | 18 | 15.4 s | vivo |
| 12-25 | 9h | Anime | Naruto: o vilão era o amigo | 62.7 | 0* | 145 | 6 | 19.0 s | 182 | 18 | 16.9 s | frio |
| 12-25 | 18h | Filmes | Homem-Aranha: o mundo esqueceu ele | 66.1 | – | – | – | – | – | – | – | neon |
| 12-25 | 18h | ImaginaSó | 11 dias sem dormir | 67.1 | – | – | – | – | – | – | – | vintage |
| 12-25 | 18h | Anime | Hunter x Hunter: o herói virou monstro | 64.1 | – | – | – | – | – | – | – | quente |

(* YouTube de hoje ainda não atualizado. – = sem dado. Comentários: 0–1 por vídeo; compartilhamentos: Jurado 8 no IG, o resto 0.)

## Padrão do canal (mediana dos últimos 20, formula.py, sem hoje) e ação

| Canal | YT | IG | TT | Ação do formula.py |
|---|---|---|---|---|
| Filme em Minutos | 1.349 | 882 | 0 | sem acerto recente |
| ImaginaSó | 1.290 | 234 | 390 | repetir "E se fizesse 50 graus aqui?" — faltava 1 (feito hoje: neve) |
| Studio Anime Flash | 1.460 | 162 | 156 | repetir "Code Geass" — faltava 1 (feito hoje: Hunter x Hunter) |

**Neve no Brasil já está em 1.290 no IG com ~11 h = 5,5x o padrão → deve entrar como ACERTO amanhã** (o formula.py ignora o dia de hoje).

## Números que importam

1. **IG premia retenção:** vídeos com tempo médio no IG ≥ 22 s → mediana **1.385 views** (13 vídeos); < 22 s → **156** (23 vídeos). Os dois que destravaram (Jurado 32,6 s — o maior tempo médio que já tivemos — e Neve 24,2 s) abrem com uma imagem única e concreta: "O jurado descobre que o culpado é ele." / "Copacabana coberta de neve na manhã de Natal."
2. **IG acima de 600 por dia:** 21/12 6/6 → 22/12 1/6 → 23/12 0/6 → 24/12 1/6 → 25/12 manhã 1/3.
3. **Filmes de Natal não destravaram:** Grinch 148, Esqueceram de Mim 130, Gremlins 466. Top Gun 449. Já **Jurado Nº 2** (2024, não é franquia) bateu 1.341 — corrige a recomendação de ontem de "só franquia grande".
4. **Anime no IG travado há 8 vídeos** (139–170 desde 22/12), contra 4/4 entre 1.385 e 1.421 em 18–21/12 (AoT, Spy x Family, Frieren, One Punch Man). A sequência "herói vira vilão" (Code Geass) deu TikTok ~1x (143, 157, 182) mas não mexeu o IG.
5. **TikTok do Filme em Minutos: 0 views em 14 de 14 posts** com métrica (18–25/12). Os outros canais fazem 114–3.285 lá → é a conta.
6. **YouTube estável** em 1.150–1.900 (Esqueceram de Mim 1.867, Jujutsu 1.696); exceções baixas: Doutor Destino **84** (20/12, com IG 1.565 — vale olhar no Studio se foi restringido), Jurado 771 e Kaiju 921 (estes com <17 h).
7. Manhã x tarde (20–24/12, mediana): só o IG de filmes difere (466 x 133); demais iguais. Semana 18–24/12: **88.389 views em 36 vídeos**.

## Melhor e pior

- **Hoje (manhã):** melhor = **E se nevasse no Brasil?** (IG 1.290 = 5,5x, 47 curtidas; TT 390 = 1,0x). Pior = **O Grinch** (IG 148 = 0,17x; TT 0). Hipótese: história que todo mundo conhece (filme de criança, clássico de Natal) e gancho sem surpresa.
- **Ontem (24/12):** melhor = **Jurado Nº 2** (IG 1.341 = 1,5x, 32,6 s, 8 compartilhamentos). Pior = **Kaiju Nº 8** (YT 921, IG 139, TT 157 com 7,1 s — a menor retenção do TikTok na semana). Hipótese: anime menos conhecido no Brasil.

## Recomendações (propostas — só viram regra se o Bruno aprovar)

1. **ImaginaSó — sequência da neve (5 vídeos):** "E se <clima/temperatura extrema> num lugar que todo brasileiro conhece?" com o cartão-postal já transformado no quadro 0 (ex.: Cristo de gelo, Avenida Paulista alagada, sertão com chuva de granizo). Base: Neve 5,5x no IG; 50 graus 5,5x; Terra inclinada 11x — os 3 maiores IG do canal são clima/planeta no Brasil.
2. **Filmes — trocar "só franquia" por "filme recente com reviravolta sobre o PRÓPRIO protagonista"** (o herói é o culpado, o mundo esquece ele, ele é o vilão), de 2023–2026, franquia ou não. Base: Jurado 1.341 e Marvel/Duna 1.298–1.565 vs. clássicos de Natal 130–466. Natal acabou: nada de filme natalino.
3. **Frase 1 = uma imagem concreta impossível, sem "No final,"**: 5 dos 14 roteiros de filmes desde 20/12 abrem com "No final," (risco de "template" e de ficar repetitivo). Base: os 2 destravadores do IG têm tempo médio 24–33 s contra mediana 156 views com < 22 s.
4. **Anime — terminada a sequência Code Geass (HxH hoje), voltar ao tipo de 18–21/12** (anime popular de ação/comédia com grande público, 4/4 acima de 1.385 no IG) com títulos ainda inéditos no canal, ex.: Chainsaw Man, Dandadan, Sakamoto Days, Blue Lock. Evitar os de nicho (Kaiju Nº 8: 7,1 s no TikTok).
5. **Contas:** TikTok do Filme em Minutos zerado em 14/14 — ver no app "Status da conta"/avisos ou fazer 1 post manual; e conferir no YouTube Studio o Short do Doutor Destino (84 views) para ver se há restrição de direitos.
