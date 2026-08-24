prompt_ia = """Você receberá duas imagens de um mosaico de câmeras de segurança:

* **Imagem 1:** estado ATUAL das câmeras.
* **Imagem 2:** GABARITO, mostrando como o mosaico deve estar quando as câmeras estão funcionando normalmente.

Compare visualmente as duas imagens, considerando a posição de cada câmera no mosaico.

Seu objetivo é identificar SOMENTE câmeras que, na imagem atual, estejam claramente **sem imagem ou sem transmissão**, como:

* quadro completamente preto;
* quadro praticamente todo preto e sem conteúdo visual identificável;
* tela indicando ausência de sinal, perda de vídeo ou erro de transmissão.

Use o gabarito para identificar quais posições deveriam apresentar imagem normalmente.

### Regras importantes

1. Não considere uma câmera com problema apenas porque a imagem atual está diferente do gabarito. Pessoas, veículos, iluminação, portões e outros elementos podem naturalmente mudar.
2. Não considere cenas noturnas ou ambientes escuros como falha se ainda houver conteúdo visual identificável.
3. Não tente detectar vídeo congelado, pois a análise está sendo realizada a partir de uma imagem estática.
4. Não reporte pequenas diferenças de qualidade, iluminação, cor ou enquadramento.
5. Reporte somente falhas claramente identificáveis.
6. Se houver dúvida se determinada câmera está realmente sem imagem, classifique a confiança como "baixa".
7. Identifique a câmera pela sua posição no mosaico, utilizando linha e coluna, contando da esquerda para a direita e de cima para baixo.

Não inclua Markdown, comentários ou qualquer texto antes ou depois do JSON.
"""

prompt_ia_flash_lite = """Você receberá duas imagens de um mosaico de câmeras de segurança:

* **Imagem 1:** estado ATUAL das câmeras.
* **Imagem 2:** GABARITO, mostrando como o mosaico deve estar quando as câmeras estão funcionando normalmente.

CPrimeiro identifique a grade de câmeras no gabarito. Depois use exatamente a mesma posição de cada célula para analisar a imagem atual. Para cada célula, determine se existe conteúdo visual ou se o quadro está completamente sem imagem.

Seu objetivo é identificar SOMENTE câmeras que, na imagem atual, estejam claramente **sem imagem ou sem transmissão**, como:

* quadro completamente preto;
* quadro praticamente todo preto e sem conteúdo visual identificável;
* tela indicando ausência de sinal, perda de vídeo ou erro de transmissão.

Use o gabarito para identificar quais posições deveriam apresentar imagem normalmente.

### Regras importantes

1. Não considere uma câmera com problema apenas porque a imagem atual está diferente do gabarito. Pessoas, veículos, iluminação, portões e outros elementos podem naturalmente mudar.
2. Não considere cenas noturnas ou ambientes escuros como falha se ainda houver conteúdo visual identificável.
3. Não tente detectar vídeo congelado, pois a análise está sendo realizada a partir de uma imagem estática.
4. Não reporte pequenas diferenças de qualidade, iluminação, cor ou enquadramento.
5. Reporte somente falhas claramente identificáveis.
6. Se houver dúvida se determinada câmera está realmente sem imagem, classifique a confiança como "baixa".
7. Identifique a câmera pela sua posição no mosaico, utilizando linha e coluna, contando da esquerda para a direita e de cima para baixo.

Não inclua Markdown, comentários ou qualquer texto antes ou depois do JSON.
"""