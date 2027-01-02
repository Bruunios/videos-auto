---
name: cem-espectadores
description: Testa um vídeo curto (Shorts, Reels, TikTok) com 100 espectadores simulados antes de postar e mostra em que segundo saem, por quê e o que consertar. Use para analisar retenção, viralização ou comparar versões.
---

# 100 espectadores

Você assiste ao vídeo por folhas de quadros e dá notas por trecho. O script transforma as notas em 100 pessoas diferentes (perfil, paciência, com ou sem som) e calcula quem sai, quando e por quê. Precisa só de Python e ffmpeg; não usa API paga nem crédito.

Responda em português do Brasil, curto. `S` abaixo é a pasta desta skill.

## Passos

1. **Preparar:** `python3 S/scripts/cem.py preparar VIDEO.mp4 PASTA --roteiro roteiro.txt`
   Gera `folha_00_abertura.jpg` (0 a 6 s, um quadro a cada 0,5 s), `folha_01.jpg` em diante (um quadro a cada 2 s) e `trechos.json`. Nos canais do Bruno o roteiro fica em `videos-auto/diario_animacao/DATA/CANAL/roteiro.txt`. Sem roteiro, leia as legendas nos quadros; se não houver legenda nem texto, peça a transcrição. Os tempos são estimados: confira com as legendas dos quadros.
2. **Assistir:** abra TODAS as folhas com Read, em ordem, sabendo só o que um estranho no feed saberia.
3. **Dar notas:** escreva `PASTA/notas.json`, um item por trecho, na mesma ordem de `trechos.json`:
   ```json
   {"resumo": "duas ou três frases: o que segura e o que derruba",
    "trechos": [{"curiosidade": 6, "emocao": 5, "visual": 4, "clareza": 7, "sem_som": 5,
      "riscos": {"lento": {"forca": 2, "texto": "a tela virou um cartão com número"}},
      "conserto": "o que mudar, concreto; só onde precisa"}]}
   ```
4. **Simular:** `python3 S/scripts/cem.py simular PASTA --titulo "Título"`. Gera `resultado.json` e `relatorio.html`.
5. **Guardar a previsão antes de postar:** `python3 S/scripts/cem.py prever PASTA --id CANAL-DATA --livro previsoes.json`.
6. **Responder:** tempo médio previsto e veredito, os 2 ou 3 trechos que mais perdem gente com o motivo, e o conserto de cada um. Envie o `relatorio.html`.

## Como dar nota

- **5 é um vídeo normal do canal**, não "ruim". Use 7 ou mais só quando um estranho pararia o dedo, e 3 ou menos quando o trecho dá motivo para sair. Se quase tudo ficou acima de 6, você está sendo gentil: refaça.
- curiosidade: falta saber algo que ele quer saber? emocao: sente algo? visual: imagem nova, em movimento, diferente da anterior? clareza: entende de primeira, sem conhecer a obra? sem_som: dá para acompanhar só com imagem e legenda?
- `riscos` é opcional, força de 1 a 3. Nomes que os perfis reconhecem: `lento`, `sem_novidade`, `ja_sei`, `erro`, `confuso`, `previsivel`, `texto_ruim`, `sem_som_perde`, `cara_de_ia`, `frio`. O `texto` aparece como motivo de saída: escreva no passado, do ponto de vista da pessoa, citando o que está na tela.
- Cena longa e calma não é defeito. Marque `lento` só quando a história não anda, e não peça mais cortes, carimbos ou textos como conserto.
- Seja mais duro com os primeiros 8 segundos.
- Não olhe as métricas do vídeo antes de dar as notas. Se já viu, diga que o teste não foi às cegas.
- Se foi você quem fez o vídeo nesta conversa, dê as notas num contexto novo, quando houver como. Senão, avise que a nota pode estar generosa.

## Testar só o roteiro

Antes de gastar crédito com a voz: `python3 S/scripts/cem.py roteiro roteiro.txt PASTA`, depois `notas.json` e `simular` como acima. Em `visual` e `sem_som`, dê nota para a cena planejada; sem plano, use 5.

## Comparar versões

Rode as duas e compare. Diferença menor que a faixa de variação mostrada no relatório é empate. Não mude notas de trechos que são iguais nas duas versões.

## Conferir com a realidade

Depois de 24 h ou mais, pegue no Buffer o tempo médio assistido no Instagram e rode:
`python3 S/scripts/cem.py conferir --livro previsoes.json --real CANAL-DATA=18.5`

Com 10 vídeos ou mais, o comando mostra se a simulação acerta a ordem dos vídeos melhor que o acaso e se erra menos que chutar sempre a média. Se não, diga isso com clareza. A média do canal e as faixas ficam em `references/perfis.json`, em `referencia`; atualize quando o histórico mudar.

## Limites a dizer

A plateia e as notas são suposições de IA. Serve para achar trecho fraco e comparar versões. Não prevê número de views, e o veredito vem de só 75 Reels de dezembro de 2026. Nunca apresente como garantia de viralizar.

## Origem

Código próprio. Ideias vieram de projetos públicos no GitHub: `th0t3p/shorts-viral-score` (avaliação às cegas), `shine9527-hash/Shine-audience-lab` (guardar a previsão antes do post), `Abhishekb3666/thumbstop` (calibrar com resultado real) e `bod-prog/multi-investor-top-picks` (painel de 100 pessoas com motivos de saída).
