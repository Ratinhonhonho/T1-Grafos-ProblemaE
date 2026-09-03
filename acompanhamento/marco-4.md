# Marco 4 — Aplicação da Busca em Largura (BFS)

## 1. Aplicação da BFS

Neste marco foi aplicada a Busca em Largura (Breadth-First Search — BFS) ao grafo utilizado nos marcos anteriores.

A BFS realiza a exploração do grafo por níveis a partir de um vértice fonte. Diferentemente da DFS, que aprofunda a busca antes de retornar, a BFS visita primeiro todos os vértices mais próximos da origem.

Para controlar a ordem de exploração, a BFS utiliza uma fila do tipo FIFO (First In, First Out).

Em grafos não ponderados, essa exploração por níveis permite encontrar a menor distância, em número de arestas, entre a origem e os demais vértices.

---

## 2. Instância utilizada

Foi utilizada a seguinte instância:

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

- 8 vértices;
- 9 arestas.

### Mapeamento dos vértices

Para facilitar a representação computacional, os identificadores foram mapeados para índices internos:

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

O mapeamento não altera os identificadores originais do problema. Ele apenas permite que os vértices sejam utilizados como índices nas estruturas auxiliares da BFS.

### Lista de adjacência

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

---

## 3. Execução manual da BFS

A BFS foi iniciada no vértice:

```text
s = 0
```

Inicialmente:

```text
queue = [0]

marked[0] = true
distTo[0] = 0
```

A fila indica quais vértices ainda precisam ter seus vizinhos explorados.

### Etapa 1 — vértice 0

Fila inicial:

```text
[0]
```

O vértice `0` é desenfileirado.

Seus vizinhos são:

```text
1, 2
```

Como ambos ainda não foram visitados:

```text
edgeTo[1] = 0
distTo[1] = 1

edgeTo[2] = 0
distTo[2] = 1
```

Os dois vértices são marcados e enfileirados.

Fila:

```text
[1, 2]
```

### Etapa 2 — vértice 1

O vértice `1` é desenfileirado.

Seus vizinhos são:

```text
0, 3, 4
```

O vértice `0` já foi visitado.

Os vértices `3` e `4` ainda não foram visitados:

```text
edgeTo[3] = 1
distTo[3] = 2

edgeTo[4] = 1
distTo[4] = 2
```

Fila:

```text
[2, 3, 4]
```

### Etapa 3 — vértice 2

O vértice `2` é desenfileirado.

Seus vizinhos são:

```text
0, 5
```

O vértice `0` já foi visitado.

O vértice `5` é descoberto:

```text
edgeTo[5] = 2
distTo[5] = 2
```

Fila:

```text
[3, 4, 5]
```

### Etapa 4 — vértice 3

O vértice `3` é desenfileirado.

Seus vizinhos são:

```text
1, 6
```

O vértice `1` já foi visitado.

O vértice `6` é descoberto:

```text
edgeTo[6] = 3
distTo[6] = 3
```

Fila:

```text
[4, 5, 6]
```

### Etapa 5 — vértice 4

O vértice `4` é desenfileirado.

Seus vizinhos são:

```text
1, 6
```

Ambos já foram visitados.

Nenhum novo vértice é adicionado.

Fila:

```text
[5, 6]
```

### Etapa 6 — vértice 5

O vértice `5` é desenfileirado.

Seus vizinhos são:

```text
2, 7
```

O vértice `2` já foi visitado.

O vértice `7` é descoberto:

```text
edgeTo[7] = 5
distTo[7] = 3
```

Fila:

```text
[6, 7]
```

### Etapa 7 — vértice 6

O vértice `6` é desenfileirado.

Seus vizinhos são:

```text
3, 4, 7
```

Todos já foram visitados.

Fila:

```text
[7]
```

### Etapa 8 — vértice 7

O vértice `7` é desenfileirado.

Seus vizinhos são:

```text
5, 6
```

Todos já foram visitados.

Fila:

```text
[]
```

Como a fila está vazia, a BFS é finalizada.

---

## 4. Níveis, predecessores e distâncias

A BFS gerou os seguintes níveis a partir da origem `0`:

```text
Nível 0: 0
Nível 1: 1, 2
Nível 2: 3, 4, 5
Nível 3: 6, 7
```

A tabela de predecessores e distâncias é:

| Vértice | edgeTo | distTo |
|--------:|-------:|-------:|
| 0 | - | 0 |
| 1 | 0 | 1 |
| 2 | 0 | 1 |
| 3 | 1 | 2 |
| 4 | 1 | 2 |
| 5 | 2 | 2 |
| 6 | 3 | 3 |
| 7 | 5 | 3 |

O valor `distTo[v]` representa a menor quantidade de arestas necessária para chegar da origem até o vértice `v`.

Por exemplo:

```text
distTo[7] = 3
```

Utilizando os predecessores:

```text
7 ← 5 ← 2 ← 0
```

Invertendo a ordem, o caminho é:

```text
0 → 2 → 5 → 7
```

Esse caminho possui três arestas.

---

## 5. Árvore da BFS

A partir dos predecessores registrados em `edgeTo`, obtemos a árvore da BFS:

```text
        0
      /   \
     1     2
    / \     \
   3   4     5
   |          |
   6          7
```

As arestas da árvore são:

```text
0 - 1
0 - 2
1 - 3
1 - 4
2 - 5
3 - 6
5 - 7
```

A árvore representa os caminhos encontrados pela BFS a partir da fonte.

Como o grafo é não ponderado, esses caminhos correspondem aos menores caminhos em número de arestas.

---

## 6. Estruturas utilizadas

### marked

A estrutura `marked` indica se um vértice já foi descoberto pela BFS.

```text
marked[v] = true
```

significa que existe um caminho da fonte até `v`.

Ela também evita que o mesmo vértice seja colocado repetidamente na fila.

### edgeTo

A estrutura `edgeTo` armazena o predecessor utilizado para descobrir cada vértice.

Exemplo:

```text
edgeTo[6] = 3
```

significa que o vértice `6` foi descoberto a partir do vértice `3`.

Essa estrutura permite reconstruir os caminhos encontrados pela BFS.

### distTo

A estrutura `distTo` armazena a menor distância da fonte até cada vértice em número de arestas.

Quando um novo vértice `w` é descoberto a partir de um vértice `v`:

```text
distTo[w] = distTo[v] + 1
```

### Fila

A BFS utiliza uma fila do tipo:

```text
FIFO — First In, First Out
```

O primeiro vértice inserido é o primeiro a ser retirado para exploração.

Essa característica é responsável pela exploração do grafo por níveis.

---

## 7. Comparação entre DFS e BFS

A DFS e a BFS permitem verificar alcançabilidade, porém realizam a exploração do grafo de maneiras diferentes.

### DFS

A DFS realiza a exploração em profundidade.

Ela visita um vizinho e continua aprofundando enquanto houver vértices não visitados.

A árvore da DFS representa alcançabilidade, mas o caminho encontrado não é necessariamente o menor caminho.

Na execução realizada no Marco 3, por exemplo, o vértice `2` foi descoberto pelo caminho:

```text
0 → 1 → 3 → 6 → 7 → 5 → 2
```

mesmo existindo uma aresta direta:

```text
0 - 2
```

Isso demonstra que o caminho registrado pela DFS depende da ordem de exploração e não necessariamente corresponde ao menor caminho.

### BFS

A BFS explora o grafo por níveis a partir da fonte.

Na mesma instância:

```text
0 → 2
```

é identificado imediatamente como um caminho de distância `1`.

Por isso, em um grafo não ponderado, a BFS permite encontrar as menores distâncias em número de arestas.

---

## 8. Escolha da BFS para o problema

No problema **A Node Too Far**, o TTL determina quantas conexões podem ser atravessadas a partir do nó de origem.

Cada aresta do grafo representa uma conexão direta entre dois nós.

Assim, para verificar se um nó pode ser alcançado com determinado TTL, é necessário conhecer a menor quantidade de arestas entre a origem e esse nó.

A condição utilizada é:

```text
distTo[v] <= TTL
```

Se essa condição for verdadeira, o vértice está dentro do alcance permitido.

Caso:

```text
distTo[v] > TTL
```

o vértice está fora do alcance permitido pelo TTL.

A BFS é mais adequada que a DFS porque calcula justamente essas menores distâncias em grafos não ponderados.

---

## 9. Relação entre BFS e TTL

Considerando a BFS iniciada no vértice `0`:

```text
Nível 0: 0
Nível 1: 1, 2
Nível 2: 3, 4, 5
Nível 3: 6, 7
```

Para:

```text
TTL = 2
```

os vértices alcançáveis são:

```text
0, 1, 2, 3, 4, 5
```

Os vértices:

```text
6, 7
```

estão a distância `3` e, portanto, ficam fora do alcance.

Logo:

```text
2 vértices não são alcançáveis dentro do TTL.
```

É importante observar que um vértice pode ser alcançável no grafo e ainda assim estar fora do TTL.

Por exemplo:

```text
marked[6] = true
distTo[6] = 3
TTL = 2
```

Existe um caminho até `6`, porém o menor caminho necessita de três arestas.

Como o TTL permite apenas duas arestas:

```text
3 > 2
```

o vértice `6` deve ser contado como não alcançável dentro daquela consulta.

---

## 10. TTL igual a zero

O TTL também pode possuir valor `0`.

Nesse caso, nenhuma aresta pode ser percorrida.

Por exemplo:

```text
Origem = 3
TTL = 0
```

A própria origem possui:

```text
distTo[3] = 0
```

Portanto, apenas o vértice `3` está dentro do alcance.

Todos os demais vértices possuem uma distância maior que zero e ficam fora do limite do TTL.

---

## 11. Mudança da origem

Os níveis e as distâncias da BFS sempre são relativos à fonte utilizada.

Por isso, quando uma consulta utiliza uma nova origem, as distâncias precisam ser calculadas novamente.

Por exemplo, utilizando o vértice `3` como nova origem:

```text
Nível 0: 3
Nível 1: 1, 6
```

Para:

```text
TTL = 1
```

os vértices dentro do alcance são:

```text
3, 1, 6
```

Não é possível utilizar os níveis calculados anteriormente a partir do vértice `0`, porque esses níveis eram relativos àquela origem.

Sempre que a fonte muda, ela passa a ser o novo nível `0`.

---

## 12. Adaptação ao problema

O algoritmo-base de BFS disponibilizado pelo professor utiliza as seguintes estruturas principais:

```text
marked
edgeTo
fila
```

Para o problema **A Node Too Far**, também é necessário conhecer a distância da origem até cada vértice.

Por isso, conceitualmente é necessária a estrutura:

```text
distTo
```

Quando um vértice `w` é descoberto a partir de um vértice `v`:

```text
edgeTo[w] = v
distTo[w] = distTo[v] + 1
```

Após a execução da BFS, um vértice deve ser contado como não alcançável dentro do TTL quando:

```text
não existe caminho da origem até ele
```

ou quando:

```text
distTo[v] > TTL
```

A estrutura `marked` sozinha não é suficiente para resolver o problema.

Ela apenas informa se existe ou não um caminho até determinado vértice.

Por exemplo:

```text
marked[7] = true
distTo[7] = 3
TTL = 2
```

O vértice foi alcançado pela BFS, mas está além do limite permitido pelo TTL.

Portanto, é necessário utilizar também a distância mínima calculada pela BFS.

Para cada nova consulta:

```text
(origem, TTL)
```

as distâncias devem ser consideradas a partir da nova origem.

---

## 13. Testes conceituais

### Teste 1 — TTL pequeno

```text
Origem = 0
TTL = 1
```

Alcançáveis:

```text
0, 1, 2
```

Fora do alcance:

```text
3, 4, 5, 6, 7
```

Resultado:

```text
5 vértices fora do alcance.
```

### Teste 2 — TTL suficiente para alcançar todos

```text
Origem = 0
TTL = 3
```

Todos os vértices estão a uma distância menor ou igual a `3`.

Resultado:

```text
0 vértices fora do alcance.
```

### Teste 3 — mudança da origem

```text
Origem = 3
TTL = 1
```

A nova origem passa a ser o nível `0`.

Alcançáveis:

```text
3, 1, 6
```

Fora do alcance:

```text
0, 2, 4, 5, 7
```

Resultado:

```text
5 vértices fora do alcance.
```

### Teste 4 — TTL igual a zero

```text
Origem = 3
TTL = 0
```

Somente a própria origem está dentro do alcance.

Alcançável:

```text
3
```

Fora do alcance:

```text
0, 1, 2, 4, 5, 6, 7
```

Resultado:

```text
7 vértices fora do alcance.
```

---

## 14. Complexidade

Utilizando lista de adjacência, a BFS possui complexidade:

```text
O(V + E)
```

onde:

- `V` representa o número de vértices;
- `E` representa o número de arestas.

A complexidade é linear porque cada vértice é visitado no máximo uma vez e as arestas são percorridas através das listas de adjacência.

Assim, à medida que a quantidade de vértices e arestas aumenta, o tempo de execução cresce linearmente em relação ao tamanho do grafo.

---

## 15. Conclusão

A execução da BFS mostrou que sua exploração por níveis permite determinar as menores distâncias entre uma fonte e os demais vértices em um grafo não ponderado.

A fila FIFO determina a ordem de exploração dos vértices, enquanto `marked` controla quais vértices já foram descobertos, `edgeTo` registra seus predecessores e `distTo` registra as menores distâncias a partir da fonte.

Essa característica está diretamente relacionada ao problema **A Node Too Far**, pois o TTL representa o limite de arestas que podem ser percorridas a partir da origem.

Enquanto a DFS é suficiente para verificar alcançabilidade, ela não garante que o caminho registrado seja o menor.

A BFS, por outro lado, explora o grafo por níveis e fornece as distâncias mínimas necessárias para decidir corretamente quais vértices estão dentro ou fora do alcance de cada consulta.

Por esse motivo, a BFS foi escolhida como o algoritmo mais adequado para a solução do problema.

---

## Referências

SEDGEWICK, Robert; WAYNE, Kevin. *Algorithms*. Addison-Wesley Professional, 2014.  
https://algs4.cs.princeton.edu/home/

NICOLETTI, Maria do Carmo; HRUSCHKA JUNIOR, Estevam R. *Fundamentos da teoria dos grafos para computação*. 3. ed. Rio de Janeiro: LTC, 2017.

UVa Online Judge. *336 - A Node Too Far*.  
https://onlinejudge.org/external/3/336.pdf
