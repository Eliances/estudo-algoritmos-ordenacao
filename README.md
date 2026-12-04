# Estudo de Algoritmos de Ordenação

**📖 [Guia didático: como cada algoritmo funciona e quando usar →](ALGORITMOS.md)**

Projeto **para estudo e comparação** de algoritmos de ordenação em Python.
Seis algoritmos ordenam a **mesma lista aleatória ao mesmo tempo**, lado a lado,
e a velocidade pode ser reduzida para acompanhar cada passo.

Embaixo de cada gráfico aparece o **código Python que está rodando**, com a
linha atual destacada. Assim dá para relacionar o que acontece nas barras com
o que acontece no código.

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
python visualizador_ordenacao.py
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
- As linhas `estado[...]` (contadores) e `yield {...}` (o que pintar nas barras) só
  servem para a visualização e ficam escondidas na tela.

## Ideias para treinar

- Implementar outro algoritmo no mesmo formato (Shell Sort, Counting Sort, Cocktail Sort…)
  e adicioná-lo à lista `ALGORITMOS`.
- Testar com listas já ordenadas ou invertidas e ver como cada algoritmo reage.
- Trocar a escolha do pivô do Quick Sort e comparar.
