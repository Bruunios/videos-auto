# Storytelling nos nossos roteiros (instalado a pedido do Bruno em 02/01/2027)
Origem: github.com/yaxeen/storytelling-skills (MIT, versão 24ef3c1, só texto). Copiamos 4 das 9: `storytelling-hooks` (núcleo), `retention-audit`, `channel-formula`, `titles-and-thumbnails`.
São **técnica de escrita**. Onde conflitar com o CLAUDE.md ou com um pedido do Bruno, valem o CLAUDE.md e o Bruno. Adaptações:
- **Não perguntar nada ao Bruno** na etapa "intake": público, tom e objetivo já estão no CLAUDE.md. Objetivo: tempo assistido e comentários.
- **Texto na tela**: não use os "text overlays" deles. A 3ª camada do gancho é a imagem do 1º quadro e a capa. Exceção: a pergunta "qual é o filme/anime?" quando o formato do dia pedir.
- **Números e fatos só verdadeiros** (ou da própria história inventada). Nunca fabrique número para assustar.
- **Não use os exemplos deles** nem frases de coach ("pare de rolar", "salve esse vídeo").
- **Duração**: 186–196 palavras, não 20–45 s. Nosso ritmo é ~3 palavras por segundo.
- **Gráfico de retenção não temos**: o Buffer só dá o tempo médio. Use a média e o teste dos 100 espectadores, marque como hipótese e não invente curva.
- **Fórmula do canal** = `diario_animacao/aprendizados.md`. Não crie outro arquivo.

## Passo a passo de todo roteiro
1. Leia `storytelling-hooks/SKILL.md` + `patterns.md` e a parte do canal no `aprendizados.md`.
2. **Promessa**: em 1 frase, o que a pessoa vem sentir ou descobrir. Cheque contra *Continuar* e *Parar*.
3. **5 ganchos diferentes**, cada um com 2 ou 3 alavancas anotadas (curiosidade, emoção, conflito, identificação, quebra de expectativa). Escolha 1 e escreva o porquê em uma linha.
4. **Conflito com dono**: alguém quer algo e algo impede, e isso aparece até ~10 s.
5. **Plante e colha**: um detalhe leve do começo volta e resolve (ou piora) algo no fim.
6. Monte no **ARCO DO ROTEIRO** (70 → pico → respiro → pico..., o maior perto do fim), com nota por frase.
7. **Fecho que conversa com o começo** (palavra, objeto ou situação do gancho) e feche toda curiosidade que abriu. Filme/anime: a última fala é a pergunta; o nome da obra é a única coisa que fica sem resposta.
8. Leia em voz alta: corte frase que não sobe a tensão, não faz rir e não prepara nada. Frase morna → veja qual alavanca falta.
9. **Título e capa em dupla**: cada um conta uma metade; 5 títulos antes de escolher; a 1ª cena confirma o que a capa prometeu.
10. Depois: teste dos 100 espectadores no roteiro. No video.json: `"ganchos": [5]`, `"gancho_escolhido"`, `"alavancas"`, `"plantio"`, `"arco"`.
Rodada da manhã, no Medir: nos vídeos que foram mal, use as perguntas do `retention-audit` (a capa e o título batem com a 1ª cena? a curiosidade fechou cedo? faltou pico no meio?) e termine com UMA instrução para o próximo.
