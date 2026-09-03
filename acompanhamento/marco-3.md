# Marco 3 — Aplicação Básica de DFS

## 1. Aplicação da DFS

Neste marco foi aplicada uma **Busca em Profundidade (DFS — Depth-First Search)** ao grafo do problema *UVA 336 — A Node Too Far*.

A DFS parte de um vértice de origem, marca esse vértice como visitado e continua explorando recursivamente o primeiro vizinho ainda não visitado.

Quando um vértice não possui mais vizinhos não visitados, a busca retorna ao vértice anterior por meio do **backtracking** e continua procurando outros vizinhos ainda não explorados.

Para tornar a execução manual mais clara, foi utilizada uma instância um pouco maior que a dos marcos anteriores.

---

## 2. Instância Utilizada

Foram consideradas 9 conexões:

```text
10 15
10 20
15 25
15 30
20 35
25 40
30 40
35 45
40 45
```

O grafo possui:

```text
|V| = 8
|E| = 9
```

Uma representação visual é:

```text
       10
      /  \
    15    20
   /  \    \
 25   30    35
   \  /      \
    40 ------ 45
```

### Mapeamento interno

Mantendo a estratégia utilizada no Marco 2:

```text
10 → 0
15 → 1
20 → 2
25 → 3
30 → 4
35 → 5
40 → 6
45 → 7
```

O grafo mapeado representa exatamente o mesmo grafo original, apenas utilizando índices internos entre `0` e `V-1`.

A lista de adjacência considerada para a execução foi:

```text
0: 1, 2
1: 0, 3, 4
2: 0, 5
3: 1, 6
4: 1, 6
5: 2, 7
6: 3, 4, 7
7: 5, 6
```

A ordem dos vizinhos da lista é importante, pois determina a ordem utilizada pela DFS durante a exploração.

---

## 3. Execução Manual da DFS

A origem escolhida foi o vértice:

```text
0
```

### Passo 1 — Vértice 0

O vértice `0` é marcado como visitado.

```text
marked[0] = true
```

Seu primeiro vizinho não visitado é `1`.

---

### Passo 2 — Vértice 1

O vértice `1` é marcado:

```text
marked[1] = true
```

Como ele foi descoberto a partir do vértice `0`:

```text
edgeTo[1] = 0
```

Sua lista é:

```text
1: 0, 3, 4
```

O `0` já está marcado, então a DFS segue para `3`.

---

### Passo 3 — Vértice 3

```text
marked[3] = true
edgeTo[3] = 1
```

Lista:

```text
3: 1, 6
```

O `1` já foi visitado.

A DFS segue para `6`.

---

### Passo 4 — Vértice 6

```text
marked[6] = true
edgeTo[6] = 3
```

Lista:

```text
6: 3, 4, 7
```

O `3` já está marcado.

A DFS segue para `4`.

---

### Passo 5 — Vértice 4

```text
marked[4] = true
edgeTo[4] = 6
```

Lista:

```text
4: 1, 6
```

Os vértices `1` e `6` já foram visitados.

Portanto, não existe outro vértice para explorar a partir de `4`.

O vértice `4` é finalizado e ocorre backtracking para `6`.

---

### Passo 6 — Retorno ao vértice 6

A DFS continua analisando:

```text
6: 3, 4, 7
```

`3` e `4` já foram visitados.

O próximo vértice ainda não marcado é `7`.

```text
marked[7] = true
edgeTo[7] = 6
```

---

### Passo 7 — Vértice 7

Lista:

```text
7: 5, 6
```

O primeiro vizinho não visitado é `5`.

```text
marked[5] = true
edgeTo[5] = 7
```

---

### Passo 8 — Vértice 5

Lista:

```text
5: 2, 7
```

O vértice `2` ainda não foi visitado.

```text
marked[2] = true
edgeTo[2] = 5
```

---

### Passo 9 — Vértice 2

Lista:

```text
2: 0, 5
```

Tanto `0` quanto `5` já foram visitados.

O vértice `2` é então finalizado.

A DFS inicia o backtracking:

```text
2 → 5 → 7 → 6 → 3 → 1 → 0
```

Cada vértice é finalizado quando todos os seus vizinhos já tiverem sido analisados.

Ao retornar ao vértice `0`, seus dois vizinhos:

```text
0: 1, 2
```

já foram visitados.

Assim, a DFS é encerrada.

---

## 4. Estados de Visita, Descoberta e Término

Durante a execução manual é possível distinguir três situações:

- **não visitado:** o vértice ainda não foi descoberto;
- **visitado:** o vértice já foi marcado pela DFS;
- **finalizado:** todos os seus vizinhos já foram analisados.

Na implementação básica da DFS, `marked[]` é utilizado para registrar se o vértice já foi visitado.

### Pré-ordem

A pré-ordem representa a sequência em que os vértices foram descobertos pela primeira vez:

```text
0, 1, 3, 6, 4, 7, 5, 2
```

### Pós-ordem

A pós-ordem representa a sequência em que os vértices foram finalizados:

```text
4, 2, 5, 7, 6, 3, 1, 0
```

O vértice `4` é o primeiro da pós-ordem porque foi o primeiro vértice cuja exploração terminou completamente.

O vértice `0` aparece por último porque a DFS começa nele e sua execução somente termina depois que todos os vértices alcançáveis já foram processados.

### Tempos de descoberta e término

Utilizando uma contagem sequencial para representar os momentos de descoberta e término:

| Vértice | Descoberta | Término |
| --- | ---: | ---: |
| 0 | 1 | 16 |
| 1 | 2 | 15 |
| 3 | 3 | 14 |
| 6 | 4 | 13 |
| 4 | 5 | 6 |
| 7 | 7 | 12 |
| 5 | 8 | 11 |
| 2 | 9 | 10 |

Esses valores representam a ordem dos eventos durante a execução manual da DFS.

---

## 5. Predecessores, Árvore de Busca e Alcançabilidade

### Predecessores

O vetor `edgeTo[]` registra através de qual vértice cada novo vértice foi descoberto.

Após a DFS:

```text
edgeTo[1] = 0
edgeTo[3] = 1
edgeTo[6] = 3
edgeTo[4] = 6
edgeTo[7] = 6
edgeTo[5] = 7
edgeTo[2] = 5
```

A origem `0` não possui predecessor.

### Árvore de busca

A árvore gerada pela DFS é:

```text
0
|
1
|
3
|
6
|\
4 7
   |
   5
   |
   2
```

As arestas da árvore são:

```text
0 — 1
1 — 3
3 — 6
6 — 4
6 — 7
7 — 5
5 — 2
```

O grafo original possui 9 arestas, enquanto a árvore da DFS possui 7.

Isso ocorre porque uma árvore com 8 vértices possui:

```text
8 - 1 = 7 arestas
```

As conexões:

```text
0 — 2
1 — 4
```

continuam existindo no grafo original, mas não fazem parte da árvore DFS.

Quando essas arestas são analisadas, os vértices correspondentes já haviam sido descobertos por outro caminho.

A árvore da DFS contém somente as arestas utilizadas para descobrir novos vértices pela primeira vez.

### Alcançabilidade

Partindo da origem `0`, todos os vértices da instância foram marcados:

```text
0, 1, 2, 3, 4, 5, 6, 7
```

Portanto, todos os 8 vértices são alcançáveis a partir de `0`.

O vetor `marked[]` ao final da busca teria:

```text
0: true
1: true
2: true
3: true
4: true
5: true
6: true
7: true
```

---

## 6. Aplicabilidade da DFS ao Problema

A DFS pode ser aplicada ao grafo do problema para verificar quais vértices são alcançáveis a partir de uma determinada origem.

Também é possível utilizar `edgeTo[]` para reconstruir um caminho encontrado pela busca.

Por exemplo, para reconstruir o caminho registrado pela DFS entre `0` e `2`:

```text
edgeTo[2] = 5
edgeTo[5] = 7
edgeTo[7] = 6
edgeTo[6] = 3
edgeTo[3] = 1
edgeTo[1] = 0
```

Voltando pelos predecessores:

```text
2 ← 5 ← 7 ← 6 ← 3 ← 1 ← 0
```

Invertendo:

```text
0 → 1 → 3 → 6 → 7 → 5 → 2
```

Entretanto, esse não é o menor caminho existente no grafo.

O grafo original possui a conexão direta:

```text
0 — 2
```

Isso demonstra uma limitação importante da DFS para o problema *A Node Too Far*.

A DFS consegue verificar **alcançabilidade**, mas não garante que um vértice seja descoberto pelo caminho com menor quantidade de arestas.

Como o TTL do problema limita a quantidade de conexões que podem ser percorridas a partir da origem, a DFS não é a busca mais adequada para resolver essa parte do problema.

A aplicação da BFS e sua relação com o TTL serão analisadas no Marco 4.

---

## 7. Adaptação Parcial e Complexidade

A implementação básica da DFS pode ser adaptada à representação construída no Marco 2.

São necessárias principalmente duas estruturas:

```text
marked[]
edgeTo[]
```

A lógica básica utilizada é:

```text
DFS(v):

    marcar v como visitado

    para cada vizinho w de v:

        se w ainda não foi visitado:

            edgeTo[w] = v

            DFS(w)
```

O mapeamento dos identificadores originais continua sendo utilizado.

Assim, uma consulta que possua um nó original, como:

```text
10
```

pode ser convertida internamente para:

```text
10 → 0
```

e a DFS pode ser executada a partir desse índice.

Neste Marco 3, a adaptação é parcial, pois a DFS é utilizada principalmente para estudar a exploração e a alcançabilidade do grafo.

A lógica específica do TTL não é incorporada à DFS.

### Complexidade

Utilizando lista de adjacência, a complexidade da DFS é:

```text
O(V + E)
```

Isso ocorre porque cada vértice alcançável é visitado uma única vez e cada aresta é examinada no máximo duas vezes em um grafo não direcionado.

Portanto, o tempo de execução cresce linearmente em relação à quantidade de vértices e arestas.

---

## 8. Referências Bibliográficas

1. SEDGEWICK, Robert; WAYNE, Kevin. *Algorithms*. Addison-Wesley Professional, 2014. Disponível online: https://algs4.cs.princeton.edu/home/

2. NICOLETTI, Maria do Carmo; HRUSCHKA JUNIOR, Estevam R. *Fundamentos da teoria dos grafos para computação*. 3. ed. Rio de Janeiro: LTC, 2017.

3. UVa Online Judge. *336 - A Node Too Far*. Disponível em: https://onlinejudge.org/external/3/336.pdf
