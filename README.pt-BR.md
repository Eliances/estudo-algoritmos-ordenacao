# Estudo de Algoritmos de Ordenação

🇺🇸 **[English version](README.md)**

**📖 [Guia didático](#-guia-didático)** (logo abaixo, clique em cada algoritmo para abrir) · [versão em página separada](ALGORITHMS.pt-BR.md)

Projeto **para estudo e comparação** de algoritmos de ordenação em Python.
Seis algoritmos ordenam a **mesma lista aleatória ao mesmo tempo**, lado a lado,
e a velocidade pode ser reduzida para acompanhar cada passo.

Embaixo de cada gráfico aparece o **código Python que está rodando**, com a
linha atual destacada. Assim dá para relacionar o que acontece nas barras com
o que acontece no código.

> A interface do programa e os nomes no código estão em inglês. Glossário rápido:
> *Steps* = passos, *Comparisons* = comparações, *Swaps/writes* = trocas/escritas,
> *Stack* = pilha de chamadas, *DONE! 1st place* = pronto, 1º lugar, *PAUSED* = pausado.

## Algoritmos

| Algoritmo | Ideia | Complexidade (média) |
|---|---|---|
| **Bubble Sort** | Compara vizinhos e troca; o maior "borbulha" para o final | O(n²) |
| **Insertion Sort** | Pega o próximo elemento e o empurra para a esquerda até o lugar certo | O(n²) |
| **Selection Sort** | Procura o menor do resto e o coloca na próxima posição | O(n²) |
| **Merge Sort** | Divide ao meio até sobrar 1 elemento e depois intercala as metades | O(n log n) |
| **Quick Sort** | Escolhe um pivô: menores à esquerda, maiores à direita, e repete | O(n log n) |
| **Heap Sort** | Monta um heap (maior no topo) e tira o topo repetidamente | O(n log n) |

## Como rodar

```bash
pip install -r requirements.txt
python sorting_visualizer.py
```

O programa abre **pausado**. Aperte **ESPAÇO** para todos começarem juntos.

## Controles

| Tecla | Ação |
|---|---|
| ESPAÇO | pausar / continuar |
| ↑ / ↓ | mais rápido / mais devagar |
| → (pausado) | avançar um passo de cada vez |
| F | alternar entre barras e círculos |
| R | nova lista aleatória |
| + / - | mais / menos elementos |
| ESC | sair |

## Como ler a tela

- 🟡 **Amarelo:** elementos sendo comparados
- 🔴 **Vermelho:** elemento sendo trocado ou escrito
- 🟢 **Verde:** elemento já na posição final
- **Faixa clara atrás das barras:** o pedaço da lista em que o algoritmo está trabalhando
- **Linha amarela no código (`>`):** a linha que vai ser executada agora
- **Linhas azuis no código:** chamadas que estão esperando outra terminar (pilha de chamadas / recursão)
- **Contadores:** passos, comparações, trocas/escritas e tamanho da pilha de chamadas

Cada **passo** é uma operação (uma comparação, uma troca/escrita ou uma divisão),
e todos os algoritmos andam no mesmo ritmo. Quem termina primeiro fez menos trabalho.

## Como funciona por dentro

- **Cada algoritmo é um gerador:** em vez de ordenar tudo de uma vez, ele faz uma
  operação e usa `yield` para devolver o controle à tela, que desenha o estado atual.
- **O código mostrado é o código real:** ele é lido do próprio arquivo com o módulo
  `inspect`, e a linha destacada vem de onde o gerador está pausado
  (`gi_frame.f_lineno`). Se você alterar um algoritmo, a tela mostra a sua versão.
- As linhas `state[...]` (contadores) e `yield {...}` (o que pintar nas barras) só
  servem para a visualização e ficam escondidas na tela.

## Ideias para treinar

- Implementar outro algoritmo no mesmo formato (Shell Sort, Counting Sort, Cocktail Sort…)
  e adicioná-lo à lista `ALGORITHMS`.
- Testar com listas já ordenadas ou invertidas e ver como cada algoritmo reage.
- Trocar a escolha do pivô do Quick Sort e comparar.

---

## 📖 Guia didático

Clique em cada item para abrir a explicação: como funciona, passo a passo com a lista `[5, 2, 4, 1, 3]`, o que observar no visualizador e quando usar.

<details>
<summary><b>Antes de começar: alguns termos</b> — conceitos básicos (O(n²), estável, recursão…)</summary>

- **Complexidade O(...)**: uma forma de dizer como o trabalho cresce quando a lista cresce.
  - **O(n²)**: dobrar o tamanho da lista ≈ **4×** mais trabalho. Com 1.000 itens, ~1.000.000 de operações.
  - **O(n log n)**: dobrar o tamanho ≈ um pouco mais que **2×** o trabalho. Com 1.000 itens, ~10.000 operações.
- **Melhor caso / pior caso**: alguns algoritmos são rápidos se a lista já está quase ordenada, e lentos em outras situações.
- **Estável**: se dois elementos são iguais, eles continuam na mesma ordem relativa em que estavam.
  Importa quando você ordena coisas com mais de um campo (ex.: ordenar alunos por nota, mantendo a ordem alfabética de quem empatou).
- **In-place (no lugar)**: ordena usando a própria lista, sem precisar de uma cópia do mesmo tamanho.
- **Recursão**: uma função que chama a si mesma para resolver um pedaço menor do problema.
  No visualizador, isso aparece no contador **Stack** (pilha) e nas **linhas azuis** do código.

</details>

<details>
<summary><b>1. Bubble Sort</b> — troca vizinhos até não haver mais trocas</summary>

### A ideia
Andar pela lista comparando **vizinhos** e trocar os dois se estiverem fora de ordem.
A cada volta completa, o **maior elemento "borbulha"** até o final, como uma bolha subindo na água.

**Analogia:** uma fila de pessoas por altura em que cada um só pode olhar para o vizinho do lado e trocar de lugar com ele.

### Passo a passo com `[5, 2, 4, 1, 3]`

**Volta 1** (leva o 5 até o fim):
```
[5, 2, 4, 1, 3]   5 > 2? sim, troca
[2, 5, 4, 1, 3]   5 > 4? sim, troca
[2, 4, 5, 1, 3]   5 > 1? sim, troca
[2, 4, 1, 5, 3]   5 > 3? sim, troca
[2, 4, 1, 3, 5]   ✔ o 5 está no lugar certo
```
**Volta 2** (leva o 4 até a penúltima posição):
```
[2, 4, 1, 3, 5]   2 > 4? não
[2, 4, 1, 3, 5]   4 > 1? sim, troca
[2, 1, 4, 3, 5]   4 > 3? sim, troca
[2, 1, 3, 4, 5]   ✔ o 4 está no lugar certo
```
**Volta 3:**
```
[2, 1, 3, 4, 5]   2 > 1? sim, troca
[1, 2, 3, 4, 5]   2 > 3? não
```
**Volta 4:** compara `1` e `2`, **nenhuma troca** → a lista já está ordenada, então para mais cedo.

### O código, em português
```
para cada volta (do fim para o começo):
    para cada par de vizinhos até o fim da volta:
        se o da esquerda for maior, troca
    se não houve nenhuma troca na volta, já está ordenado: para
```

### O que observar no visualizador
- As barras **verdes aparecem da direita para a esquerda**: a cada volta, mais um elemento fica no lugar.
- O par **amarelo** anda sempre da esquerda para a direita, um passo de cada vez.
- Costuma ser um dos **últimos a terminar**.

### Quando usar
- **Para aprender.** É o algoritmo mais fácil de entender.
- Na prática quase nunca é a melhor opção. Só é razoável para listas minúsculas ou quase ordenadas.

| Melhor caso | Caso médio | Pior caso | Memória extra | Estável |
|---|---|---|---|---|
| O(n) | O(n²) | O(n²) | O(1) | Sim |

</details>

<details>
<summary><b>2. Insertion Sort</b> — encaixa cada elemento na parte já ordenada</summary>

### A ideia
Dividir a lista em duas partes: a da **esquerda já ordenada** e a da direita ainda bagunçada.
Pegar o próximo elemento da parte bagunçada e **ir empurrando para a esquerda** até encontrar o lugar certo dele.

**Analogia:** é exatamente como a maioria das pessoas **organiza cartas de baralho na mão**: pega uma carta nova e encaixa no lugar certo entre as que já estão ordenadas.

### Passo a passo com `[5, 2, 4, 1, 3]`
A barra `|` separa a parte ordenada (esquerda) da que falta.
```
[5 | 2, 4, 1, 3]    pega o 2: 2 < 5, empurra para a esquerda
[2, 5 | 4, 1, 3]    pega o 4: 4 < 5, empurra; 4 > 2, para
[2, 4, 5 | 1, 3]    pega o 1: passa pelo 5, pelo 4 e pelo 2
[1, 2, 4, 5 | 3]    pega o 3: passa pelo 5 e pelo 4; 3 > 2, para
[1, 2, 3, 4, 5]     ✔
```

### O código, em português
```
para cada elemento, a partir do segundo:
    enquanto ele for menor que o vizinho da esquerda:
        troca os dois (ele anda uma casa para a esquerda)
```

### O que observar no visualizador
- A **faixa clara** atrás das barras é a parte já ordenada e **cresce da esquerda para a direita**.
- Dentro da faixa, as barras formam sempre uma "escadinha" crescente.
- Teste com uma lista quase ordenada: ele fica **muito** rápido.

### Quando usar
- **Listas pequenas** (algumas dezenas de itens): costuma ser mais rápido que os algoritmos "espertos", porque é muito simples.
- **Listas quase ordenadas**: chega perto de O(n).
- **Dados que chegam aos poucos**: dá para ir inserindo cada novo item no lugar certo.
- É usado **dentro** de algoritmos profissionais: o `sorted()` do Python usa um algoritmo híbrido
  (Timsort, e nas versões recentes uma variação dele chamada Powersort) que ordena pedaços pequenos
  com Insertion Sort e depois junta tudo como o Merge Sort.

| Melhor caso | Caso médio | Pior caso | Memória extra | Estável |
|---|---|---|---|---|
| O(n) | O(n²) | O(n²) | O(1) | Sim |

</details>

<details>
<summary><b>3. Selection Sort</b> — escolhe o menor do resto, um por vez</summary>

### A ideia
Procurar o **menor elemento** da lista inteira e colocá-lo na primeira posição.
Depois procurar o menor do que sobrou e colocá-lo na segunda posição. E assim por diante.

**Analogia:** escolher times na educação física: você olha todo mundo que sobrou, escolhe o "melhor" e coloca na fila. Repete.

### Passo a passo com `[5, 2, 4, 1, 3]`
```
[5, 2, 4, 1, 3]   menor de tudo = 1, troca com a posição 0
[1, 2, 4, 5, 3]   menor do resto [2, 4, 5, 3] = 2, já está no lugar
[1, 2, 4, 5, 3]   menor do resto [4, 5, 3] = 3, troca com a posição 2
[1, 2, 3, 5, 4]   menor do resto [5, 4] = 4, troca com a posição 3
[1, 2, 3, 4, 5]   ✔
```

### O código, em português
```
para cada posição i:
    procura o menor elemento de i até o fim
    troca o menor com a posição i
```

### O que observar no visualizador
- As barras **verdes aparecem da esquerda para a direita**, uma por vez.
- Faz **muitas comparações** (o contador sobe rápido), mas **pouquíssimas trocas** (no máximo n − 1).
  Compare o contador de trocas dele com o do Bubble Sort.
- Ele **não fica mais rápido** com lista quase ordenada: sempre olha tudo.

### Quando usar
- Quando **escrever/trocar é caro** e comparar é barato (ex.: memórias que se desgastam a cada escrita).
- Para aprender. Na prática, o Insertion Sort costuma ser melhor entre os simples.

| Melhor caso | Caso médio | Pior caso | Memória extra | Estável |
|---|---|---|---|---|
| O(n²) | O(n²) | O(n²) | O(1) | Não |

</details>

<details>
<summary><b>4. Merge Sort</b> — divide ao meio e intercala</summary>

### A ideia
**Dividir para conquistar.**
1. **Dividir** a lista ao meio, e cada metade ao meio de novo, até sobrarem listas de **1 elemento** (uma lista de 1 elemento já está ordenada!).
2. **Intercalar** (no código, `merge`) as listas pequenas, sempre juntando duas listas ordenadas em uma lista ordenada maior.

O truque é que **juntar duas listas já ordenadas é fácil**: basta comparar o primeiro de cada uma e pegar o menor.

**Analogia:** dois montes de provas, cada um já em ordem alfabética. Para juntar, você olha a prova de cima de cada monte e pega sempre a que vem antes.

### Passo a passo com `[5, 2, 4, 1, 3]`
**Dividindo:**
```
              [5, 2, 4, 1, 3]
             /               \
        [5, 2]              [4, 1, 3]
        /    \              /       \
      [5]    [2]          [4]      [1, 3]
                                   /    \
                                 [1]    [3]
```
**Intercalando (de baixo para cima, primeiro o lado esquerdo, como no código):**
```
[5] + [2]            → [2, 5]
[1] + [3]            → [1, 3]
[4] + [1, 3]         → [1, 3, 4]
[2, 5] + [1, 3, 4]   → [1, 2, 3, 4, 5]  ✔
```
Detalhe do último merge:
```
esquerda [2, 5]   direita [1, 3, 4]   resultado
 2 vs 1 → pega 1                      [1]
 2 vs 3 → pega 2                      [1, 2]
 5 vs 3 → pega 3                      [1, 2, 3]
 5 vs 4 → pega 4                      [1, 2, 3, 4]
 sobrou o 5 → copia                   [1, 2, 3, 4, 5]
```

### O código, em português
```
merge_sort(pedaço):
    se o pedaço tem 0 ou 1 elemento: já está ordenado, volta
    ordena a metade da esquerda   (chamada recursiva)
    ordena a metade da direita    (chamada recursiva)
    intercala as duas metades
```

### O que observar no visualizador
- A **faixa clara** mostra o pedaço que está sendo trabalhado; ela fica **pequena** no começo e vai **crescendo**.
- Aparecem pequenas "escadinhas" ordenadas que vão se juntando em escadinhas maiores.
- O contador **Stack** (pilha) sobe e desce, e as **linhas azuis** no código mostram as chamadas de `merge_sort` esperando.
- Durante o merge você pode ver **duas barras iguais** por um instante: é só um valor sendo copiado.

### Quando usar
- Quando você precisa de **desempenho garantido**: é sempre O(n log n), nunca degrada.
- Quando precisa de **estabilidade** (manter a ordem de elementos iguais).
- Para **listas encadeadas** e para **dados que não cabem na memória** (ordenação externa: ordena pedaços, salva em disco, depois intercala).
- Desvantagem: precisa de **memória extra** do tamanho da lista para fazer as cópias.

| Melhor caso | Caso médio | Pior caso | Memória extra | Estável |
|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n log n) | O(n) | Sim |

</details>

<details>
<summary><b>5. Quick Sort</b> — separa menores e maiores que um pivô</summary>

### A ideia
Também é **dividir para conquistar**, mas de outro jeito:
1. Escolher um elemento chamado **pivô** (aqui, o último do pedaço).
2. **Particionar** (no código, `partition`): colocar todos os **menores que o pivô à esquerda** e os **maiores à direita**.
   Depois disso, **o pivô já está na posição final**!
3. Repetir o processo (recursivamente) no lado esquerdo e no lado direito.

**Analogia:** separar uma pilha de provas usando "M" como referência: tudo antes de M num monte, tudo depois em outro. Depois separa cada monte de novo.

**Diferença para o Merge Sort:** o Merge divide "de qualquer jeito" (ao meio) e tem o trabalho **na hora de juntar**.
O Quick tem o trabalho **na hora de dividir** (particionar) e depois não precisa juntar nada.

### Passo a passo com `[5, 2, 4, 1, 3]`
**Partição com pivô = 3.** `i` marca onde vai o próximo elemento menor que o pivô.
```
[5, 2, 4, 1, 3]   5 < 3? não
[5, 2, 4, 1, 3]   2 < 3? sim, troca com a posição i=0 → [2, 5, 4, 1, 3], i=1
[2, 5, 4, 1, 3]   4 < 3? não
[2, 5, 4, 1, 3]   1 < 3? sim, troca com a posição i=1 → [2, 1, 4, 5, 3], i=2
coloca o pivô na posição i=2                         → [2, 1, 3, 5, 4]
                                                              ✔ 3 no lugar final
```
Agora repete nos dois lados:
```
esquerda [2, 1] com pivô 1  → [1, 2]
direita  [5, 4] com pivô 4  → [4, 5]
resultado: [1, 2, 3, 4, 5]  ✔
```

### O código, em português
```
quick_sort(pedaço):
    se o pedaço tem 0 ou 1 elemento: volta
    p = particionar(pedaço)        (o pivô vai para a posição p)
    quick_sort(antes de p)
    quick_sort(depois de p)
```

### O que observar no visualizador
- As barras **verdes aparecem "espalhadas"**: cada pivô vai direto para a posição final, onde quer que ela esteja.
- A **faixa clara** mostra o pedaço sendo particionado, e ela vai ficando cada vez menor.
- Geralmente é um dos **primeiros a terminar**.
- **Experimente:** com uma lista **já ordenada**, essa versão (pivô = último elemento) cai no **pior caso**, porque o pivô sempre fica numa ponta e a divisão fica desequilibrada.

### Quando usar
- É um dos **mais rápidos na prática** para dados em memória: faz pouca coisa por passo e usa bem a memória cache.
- É a base de muitas implementações reais, como o `qsort` do C e o `std::sort` do C++
  (que usa o *Introsort*: Quick Sort que troca para Heap Sort se a recursão ficar funda demais, e Insertion Sort nos pedaços pequenos).
- Cuidado com o pior caso. Versões profissionais escolhem o pivô de forma mais esperta (aleatório, ou a mediana de três elementos).
- Não é estável.

| Melhor caso | Caso médio | Pior caso | Memória extra | Estável |
|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n²) | O(log n) (pilha) | Não |

</details>

<details>
<summary><b>6. Heap Sort</b> — tira sempre o maior do topo de um heap</summary>

### A ideia
Usa uma estrutura chamada **heap** (monte): uma árvore em que **todo "pai" é maior que seus "filhos"**.
Por isso, **o maior elemento fica sempre no topo** (posição 0).

A árvore é guardada dentro da própria lista, sem ponteiros:
- os filhos da posição `i` ficam nas posições `2*i + 1` e `2*i + 2`.

```
lista: [5, 3, 4, 1, 2]

árvore:        5          (posição 0)
             /   \
            3     4       (posições 1 e 2)
           / \
          1   2           (posições 3 e 4)
```

O algoritmo tem duas fases:
1. **Montar o heap** a partir da lista bagunçada.
2. Repetir: **trocar o topo (o maior) com o último** elemento do heap, **diminuir o heap** em 1
   e **"afundar"** (no código, `sift_down`) o novo topo até ele voltar para o lugar certo na árvore.

**"Afundar"** = comparar com os filhos; se algum filho for maior, trocar com o maior filho e continuar descendo.

**Analogia:** um campeonato de "rei da montanha": o mais forte fica no topo. Você tira o campeão, coloca alguém qualquer no topo, e ele vai perdendo disputas e descendo até o lugar dele. O novo mais forte sobe.

### Passo a passo com `[5, 2, 4, 1, 3]`
**Fase 1 — montar o heap:**
```
[5, 2, 4, 1, 3]   afunda o 2 (posição 1): filhos 1 e 3, o 3 é maior, troca
[5, 3, 4, 1, 2]   afunda o 5 (posição 0): filhos 3 e 4, o 5 já é maior
heap pronto: [5, 3, 4, 1, 2]
```
**Fase 2 — tirar o maior repetidamente** (a barra `|` separa o heap da parte já ordenada):
```
troca topo e último:  [2, 3, 4, 1 | 5]   afunda o 2 → [4, 3, 2, 1 | 5]
troca topo e último:  [1, 3, 2 | 4, 5]   afunda o 1 → [3, 1, 2 | 4, 5]
troca topo e último:  [2, 1 | 3, 4, 5]   o 2 já é maior que o filho
troca topo e último:  [1 | 2, 3, 4, 5]
resultado: [1, 2, 3, 4, 5]  ✔
```

### O código, em português
```
heap_sort(lista):
    monta o heap (afunda cada "pai", de baixo para cima)
    para fim de n-1 até 1:
        troca o topo (maior) com a posição fim
        afunda o novo topo, considerando só o heap até fim

afundar(raiz):
    enquanto algum filho for maior que a raiz:
        troca a raiz com o maior filho e desce para lá
```

### O que observar no visualizador
- Na primeira fase as barras parecem "quase bagunçadas", mas as grandes vão para a esquerda (o topo da árvore).
- Na segunda fase, as barras **verdes aparecem da direita para a esquerda** e a **faixa clara** (o heap) **diminui**.
- As comparações pulam de longe (posição `i` com `2i+1`), por isso o par amarelo "salta" pela lista.

### Quando usar
- Quando precisa de **O(n log n) garantido sem memória extra** (o Merge Sort precisa de memória, o Quick Sort tem pior caso ruim).
- A estrutura **heap** sozinha é muito útil: **filas de prioridade** (ex.: o próximo processo a rodar, o algoritmo de Dijkstra) e
  **pegar os k maiores/menores** de uma lista grande. Em Python: módulo `heapq`.
- Na prática costuma ser um pouco mais lento que o Quick Sort, e não é estável.

| Melhor caso | Caso médio | Pior caso | Memória extra | Estável |
|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n log n) | O(1) | Não |

</details>

<details>
<summary><b>Comparação geral</b> — tabela com todos lado a lado</summary>

| Algoritmo | Melhor | Médio | Pior | Memória extra | Estável | Em uma frase |
|---|---|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Sim | Troca vizinhos até não haver mais trocas |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | Sim | Encaixa cada elemento na parte já ordenada |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | Não | Escolhe o menor do resto, um por vez |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Sim | Divide ao meio e intercala |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | Não | Separa menores e maiores que um pivô |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | Não | Tira sempre o maior do topo de um heap |

**Quanto isso faz diferença?** Para uma lista de 1.000.000 de itens:
- O(n²) ≈ 1.000.000.000.000 operações (pode levar horas);
- O(n log n) ≈ 20.000.000 operações (uma fração de segundo).

</details>

<details>
<summary><b>Qual usar?</b> — quando usar cada um + exercícios</summary>

- **No dia a dia em Python:** use `sorted(lista)` ou `lista.sort()`. São rápidos, estáveis e muito bem testados.
  Implementar na mão serve para **aprender**, que é o objetivo deste projeto.
- **Lista pequena ou quase ordenada:** Insertion Sort.
- **Precisa de estabilidade ou de desempenho garantido:** Merge Sort.
- **Mais rápido na média, em memória:** Quick Sort (com uma boa escolha de pivô).
- **Garantia de O(n log n) sem gastar memória:** Heap Sort.
- **Trocas muito caras:** Selection Sort.
- **Para entender a ideia de ordenação:** Bubble Sort.

### Exercícios sugeridos com o visualizador
1. Rode com **10 elementos** e a velocidade bem baixa, usando a **seta →**, e acompanhe cada linha do código.
2. Aumente para **100 elementos** (tecla `+`) e veja a diferença entre os O(n²) e os O(n log n).
3. Mude a geração da lista em `create_panels` para uma lista **já ordenada** ou **invertida** e observe quem melhora e quem piora.
4. Mude o pivô do Quick Sort para o **elemento do meio** e compare de novo com a lista já ordenada.

</details>
