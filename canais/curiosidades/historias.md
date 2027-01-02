# ImaginaSó — histórias inventadas (pedido do Bruno em 01/01/2027)

"A gente cria a história, mas com uma consequência: e se todo mundo só andasse a pé, não existissem carros?" (Bruno)

É o "E se...?" de sempre do canal, só que contado como história, por alguém que **vive naquele mundo**.
Narrador fixo: **Nico** (`nico`: cabelo cacheado castanho-avermelhado, óculos, blusa verde, lenço amarelo). Família: **vó Nena** (`vo_nena`: coque branco, blusa roxa).
Use sempre o mesmo visual. Personagens e histórias são NOSSOS: não usar premissa, nome, cena ou visual de outro canal (nada do "Miguel" nem de "Nessa cidade...").

## Como é uma história
- **Uma mudança só no mundo**, simples, que qualquer um entende em 1 segundo e já imaginou. Dita na 1ª frase como "E se...?".
- **Tudo é consequência dessa mudança.** Pergunte "e aí, o que mudaria?" e siga a corrente: primeiro o óbvio, depois o engraçado, depois o que ninguém pensou. Nada de
  magia extra, monstro ou mistério solto: o mundo muda uma regra e o resto obedece à lógica.
- Estrutura: a mudança → 3 a 5 consequências no dia a dia (as boas e as chatas) → um problema que só existe por causa dela, com o Nico no meio → como se resolve →
  pergunta que compara aquele mundo com o nosso.
- Uma situação principal, poucos personagens, fala simples. Mostre a consequência acontecendo na cena, não só na fala.
- Leve e para qualquer idade, sem violência e sem criança em perigo.
- É imaginação: não apresente como fato. Número citado (distância, tempo) tem que fazer sentido. Na descrição: "História original do ImaginaSó".

## Continuação
Se passar da mediana do canal (tempo no Instagram ou comentários), faça a parte 2 na próxima vaga, com outra consequência do mesmo mundo. Até 3 partes.
Cada parte funciona sozinha: 1 frase lembra a mudança. Não conta como tema repetido.

## Banco de ideias (marque `usada` com a data; crie novas quando restarem 3; confira o historico_animacao.json)
| Ideia | Situação |
|---|---|
| E se não existissem carros e todo mundo só andasse a pé? | usada 02/01/2027 (tarde, parte 1: a vó e o hospital) |
| E se ninguém precisasse dormir? | nova |
| E se o dinheiro não existisse? | nova |
| E se cada pessoa só pudesse falar cem palavras por dia? | nova |
| E se o celular só funcionasse uma hora por dia? | nova |
| E se todo mundo tivesse o mesmo rosto? | nova |
| E se a noite durasse uma semana? | nova |

## Roteiro pronto: o mundo sem carros (versão 2, com storytelling e arco, 02/01/2027)
Título: "E se não existissem carros? #curiosidades" · Plantio: o silêncio e as pernas do carteiro, que voltam no clímax. Fecho: conversa com a 1ª frase.
Arco: 70 (avó) → 90 (dez horas) → respiro (silêncio, quintal, tênis) → 85 (avó cai) → 95 (faltavam trinta e oito, silêncio) → respiro curto (a porta) → 100 (a rua inteira) → pergunta.
Cenas aprovadas pelo Bruno em `engine/scenes_exemplo_tecnicas.py` + `engine/bg49.py`: reaproveite avenida, cidade de cima, mapa na parede (troque o desenho do tênis pelo hospital), sombra dos carros, passarinho,
horta, carteiro, banco dos tênis e vitrine, acertando `at=` e os tempos pela voz nova. A cena 1 é NOVA (a avó, o telefone, a rua vazia pela janela), e também as da avó até o fim, no mesmo estilo, em `bg50.py`+.
O carteiro do clímax é o mesmo `theo` da cena do carteiro. Nada de susto pesado com a avó: ela senta no chão e leva a mão à testa, sem machucado.

E se a sua avó passasse mal, e não existissem carros? No meu mundo, todo mundo só anda a pé. Eu sou o Nico. E o hospital mais perto fica a dez horas de caminhada. Tirando isso, aqui é bom. A primeira coisa que você ia estranhar é o silêncio. Dá pra ouvir passarinho no meio da avenida. A rua virou quintal. O carteiro tem as pernas mais fortes da cidade. E eu já gastei quatro tênis esse ano. Tênis aqui é mais caro que celular. Só que ontem a minha avó caiu na cozinha. Não dava pra esperar. Eu coloquei ela numa maca com rodinha e comecei a puxar. No segundo quilômetro, as minhas pernas travaram. Ainda faltavam trinta e oito. Eu gritei, e a rua ficou em silêncio. Aí uma porta abriu. Era o carteiro. Ele pegou a maca e saiu correndo. Depois abriu outra porta. E outra. A rua inteira veio. Cada vizinho levou a minha avó por um pedaço do caminho. A gente chegou de madrugada, e ela ficou bem. No seu mundo, de carro, ela chegaria em meia hora. Mas será que alguém abriria a porta?
