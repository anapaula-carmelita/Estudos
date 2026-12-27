# Matrix Layer Rotation (HackerRank)

- **Dificuldade:** Hard
- **Categoria:** Problem Solving / Implementation
- **Linguagem:** Python 3
- **Link do problema:** [Matrix Layer Rotation](https://www.hackerrank.com/challenges/matrix-rotation-algo/problem)
- [**Solução**](https://github.com/anapaula-carmelita/Estudos/blob/main/python/HackerRank/MatrixRotation.py)

## Objetivo

Dada uma matriz `m × n` (com `min(m, n)` garantidamente par) e um inteiro positivo `r`, rotacionar cada camada concêntrica da matriz `r` vezes no sentido **anti-horário** e imprimir o resultado.

## Estratégia da Solução

Em vez de simular `r` rotações completas na matriz inteira (o que estoura o tempo limite quando `r` é muito grande), a solução trata **uma camada por vez** em 4 etapas:

1. **Delimitação das camadas**
   - Como cada camada consome 2 linhas e 2 colunas, existem exatamente `min(m, n) // 2` camadas.
   - Para cada camada `c`, são definidos 4 limites: `topo`, `base`, `esq` e `dire`.

2. **Extração para lista 1D (sem repetir cantos)**
   - Os elementos da borda são percorridos em sentido horário e armazenados em `camada`:
     - **Topo:** `matrix[topo][esq:dire+1]` (inclui os dois cantos superiores).
     - **Direita:** da linha `topo + 1` até `base`.
     - **Base:** `matrix[base][esq:dire]` invertido com `[::-1]` (inclui o canto inferior esquerdo, sem repetir o direito).
     - **Esquerda:** da linha `base - 1` até `topo + 1`.

3. **Rotação otimizada com aritmética modular**
   - Como uma camada de tamanho `L` volta exatamente ao estado original a cada `L` passos, basta calcular o resto da divisão:

   ```text
   k = r % L
   ```

   - Como a extração foi feita no sentido horário, girar a matriz no sentido anti-horário equivale a deslocar a lista `k` posições para a esquerda usando fatiamento (*slice*):

   ```python
   lista = camada[k:] + camada[:k]
   ```

4. **Escrita de volta na própria matriz**
   - Os valores rotacionados são devolvidos à matriz seguindo exatamente a mesma ordem da extração, usando atribuição por *slice* (*slice assignment*) no topo e na base (invertendo a base de volta com `[::-1]`) e laços `while` nas colunas laterais.
   - Ao final, cada linha é impressa com `print(*linha)`.

## Complexidade

- **Tempo:** `O(m · n)`, pois cada elemento da matriz é lido e reescrito apenas uma vez (independente do valor de `r`).
- **Espaço:** `O(m · n)` na versão atual por conta da lista auxiliar `camadas` — sem ela, cai para `O(m + n)`, já que apenas uma camada é mantida em memória por vez.

## Principais Aprendizados em Python

- Fatiamento (*slicing*) e inversão de listas com `[::-1]`.
- Atribuição por *slice* (*slice assignment*) para atualizar trechos de linhas diretamente na matriz.
- Impressão formatada com desempacotamento (`print(*linha)`).
- Perceber que fazer a primeira solução passar é apenas a primeira etapa — sempre há espaço para refinar legibilidade, memória e fluência na linguagem depois que os testes ficam verdes.

## Possíveis Melhorias Futuras

- Remover a lista auxiliar `camadas` (que não é usada depois), reduzindo o espaço auxiliar de `O(m · n)` para `O(m + n)`.
- Pular a reescrita da camada quando `k == 0`.
- Alinhar os nomes `m` e `n` dentro da função com o bloco principal (`m` para linhas e `n` para colunas).
- Trocar os laços `while` por `for` com `range()` ou refatorar a navegação das bordas usando um gerador (`yield`) para evitar duplicar a lógica de leitura e escrita.
