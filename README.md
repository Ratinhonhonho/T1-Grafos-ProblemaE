# T1 — Resolução de Problemas com Grafos

## Problema

Este trabalho resolve o problema **UVa 336 — A Node Too Far**.

O problema apresenta uma rede formada por nós conectados entre si e, para cada consulta, informa um nó de origem e um valor de **TTL (Time To Live)**. O objetivo é determinar quantos nós da rede **não podem ser alcançados a partir da origem dentro do limite de TTL informado**.

Cada aresta representa uma conexão direta entre dois nós. Como o problema considera apenas a quantidade de conexões percorridas e não apresenta pesos, o grafo é modelado como **não direcionado e não ponderado**.

## Integrantes

- Renato Romano — 242604
- Antônio Eduardo — matrícula a adicionar
- Yan Felipe — matrícula a adicionar

## Linguagem

A solução foi implementada em **Python 3**.

## Estrutura do projeto

```text
T1/
├── README.md
├── acompanhamento/
│   ├── marco-1.md
│   ├── marco-2.md
│   ├── marco-3.md
│   └── marco-4.md
├── src/
│   ├── main.py
│   ├── graph.py
│   ├── bag.py
│   ├── breadth_first_paths.py
│   └── utils/
│       └── linklist.py
├── evidencias/
│   └── accepted.png | accepted.pdf
├── apresentacao/
│   └── apresentacao.pdf
└── dados/
    └── casos-de-teste.txt
```

## Como executar

A partir da pasta `src`, execute:

```powershell
Get-Content ..\dados\casos-de-teste.txt | py main.py
```

Também é possível executar:

```powershell
py main.py
```

e fornecer a entrada pela entrada padrão. O programa lê os dados por `stdin`, portanto não depende de um arquivo fixo.

## Modelagem do problema

A rede foi modelada como um **grafo não direcionado e não ponderado**.

- Cada nó da rede corresponde a um vértice.
- Cada conexão direta corresponde a uma aresta.
- Como a conexão pode ser percorrida nos dois sentidos, o grafo é não direcionado.
- Como o problema considera apenas a quantidade de conexões percorridas, as arestas não possuem pesos.

O TTL não é peso de aresta. Ele é um limite associado à consulta e indica o número máximo de arestas que podem ser percorridas a partir da origem.

## Mapeamento dos vértices

Os identificadores fornecidos pelo problema não são necessariamente consecutivos nem começam em zero. Como a classe `Graph` trabalha internamente com índices de `0` até `V - 1`, foi criado um dicionário de mapeamento:

```text
ID original → índice interno
```

Exemplo:

```text
10 → 0
15 → 1
20 → 2
25 → 3
```

As conexões são armazenadas inicialmente e, depois que todos os vértices distintos são identificados, o grafo é criado com:

```python
V = len(id_para_indice)
g = Graph(V)
```

Depois, cada aresta é adicionada usando os índices internos.

## Representação computacional

O grafo é representado por **lista de adjacência**.

A classe `Graph` mantém:

```python
self.adj = [Bag() for _ in range(self.V)]
```

Cada posição corresponde a um vértice e contém uma `Bag` com seus vizinhos.

Como o grafo é não direcionado, ao adicionar uma aresta entre `v` e `w`, as duas adjacências são registradas:

```python
self.adj[v].add(w)
self.adj[w].add(v)
```

A estrutura `Bag` utiliza uma lista ligada simples baseada em `Node` e `LinkIterator`.

## Algoritmo utilizado

Foi utilizada a **Busca em Largura (Breadth-First Search — BFS)**.

A BFS é adequada porque o grafo é não ponderado e o problema exige conhecer a menor quantidade de arestas entre a origem e os demais vértices.

A busca utiliza uma fila FIFO (`deque`). Durante a execução, os vértices são descobertos por níveis de distância em relação à origem.

## Estruturas utilizadas na BFS

A classe `BreadthFirstPaths` utiliza:

- `marked`: indica se o vértice foi alcançado;
- `edge_to`: armazena o predecessor;
- `dist_to`: armazena a menor quantidade de arestas desde a origem.

Quando um novo vizinho `w` é descoberto a partir de `v`, sua distância é calculada por:

```python
self.dist_to[w] = self.dist_to[v] + 1
```

## Implementação de referência

A implementação foi baseada nas estruturas e algoritmos disponibilizados no material da disciplina, derivados da biblioteca **algs4**, associada à obra de Robert Sedgewick e Kevin Wayne.

Foram utilizadas como referência principalmente as estruturas `Graph`, `Bag`, os utilitários de lista ligada e a implementação de `BreadthFirstPaths`.

A versão Python utilizada como referência da BFS possuía marcação de vértices e predecessores. A implementação de referência em Java também apresentava o vetor de distâncias, utilizado como base para a adaptação em Python.

## Alterações realizadas

A principal adaptação na BFS foi a inclusão de:

```python
self.dist_to = [0 for _ in range(G.V)]
```

e do cálculo:

```python
self.dist_to[w] = self.dist_to[v] + 1
```

Isso permite armazenar a menor distância, em número de arestas, entre a origem e cada vértice alcançado.

Também foi necessário adaptar os identificadores arbitrários dos vértices para índices internos consecutivos.

Os imports originais da biblioteca `algs4` foram alterados para imports locais, permitindo que todos os módulos necessários estejam dentro da pasta `src`.

## Aplicação do TTL

Depois da BFS, cada vértice é considerado fora do alcance quando:

```python
not bfs.has_path_to(v)
```

ou quando:

```python
bfs.dist_to[v] > ttl
```

Assim, um vértice é contado como não alcançável se não existir caminho até ele ou se a menor distância ultrapassar o TTL.

Quando `dist_to[v] == TTL`, o vértice ainda está dentro do limite.

## Tratamento de origem inexistente

Se a origem da consulta não aparecer no mapeamento, a BFS não é executada e todos os vértices da rede são considerados não alcançáveis:

```python
if origem not in id_para_indice:
    nao_alcancaveis = V
```

## Leitura da entrada

A entrada é lida por:

```python
dados = list(map(int, sys.stdin.read().split()))
```

Cada rede começa com `NC`, o número de conexões. Depois são lidos `NC` pares de vértices.

As consultas são pares:

```text
origem TTL
```

O par `0 0` encerra as consultas da rede atual. Um `NC = 0` encerra toda a entrada.

## Complexidade

Com lista de adjacência, uma execução da BFS possui complexidade:

```text
O(V + E)
```

A contagem dos vértices fora do TTL custa `O(V)`.

Assim, para cada consulta cuja origem exista, a complexidade permanece `O(V + E)`.

O espaço auxiliar da BFS é `O(V)`, além do armazenamento do grafo em `O(V + E)`.

## Casos de teste

O arquivo `dados/casos-de-teste.txt` contém o exemplo oficial utilizado durante a validação.

A execução:

```powershell
Get-Content ..\dados\casos-de-teste.txt | py main.py
```

produziu:

```text
Case 1: 5 nodes not reachable from node 35 with TTL = 2.
Case 2: 1 nodes not reachable from node 35 with TTL = 3.
Case 3: 8 nodes not reachable from node 1 with TTL = 1.
Case 4: 5 nodes not reachable from node 1 with TTL = 2.
Case 5: 3 nodes not reachable from node 3 with TTL = 2.
Case 6: 1 nodes not reachable from node 3 with TTL = 3.
```

Também foram testados separadamente:

- TTL igual a zero;
- origem inexistente;
- grafo desconectado;
- múltiplas redes;
- múltiplas consultas.

## Evidência de Accepted

Devido à indisponibilidade do sistema de cadastro e autenticação do UVa Online Judge no período de finalização do trabalho, não foi possível realizar a submissão oficial da solução na plataforma.

Foram realizadas tentativas de criação e confirmação de conta, porém o e-mail de verificação necessário para acesso ao sistema não foi recebido, mesmo após verificação da caixa de entrada e spam.

Como alternativa de validação, a implementação foi testada utilizando:

- o exemplo oficial do problema UVa 336 — A Node Too Far;
- casos com TTL igual a zero;
- origem inexistente no grafo;
- grafo desconectado;
- múltiplas redes;
- múltiplas consultas.

A saída obtida para o exemplo oficial coincidiu com a saída esperada do problema.

Assim que a plataforma estiver acessível, a submissão oficial poderá ser realizada e a evidência de `Accepted` adicionada à pasta `evidencias/`.

## Uso de Inteligência Artificial

Foi utilizada Inteligência Artificial como ferramenta de apoio no desenvolvimento do trabalho, principalmente para:

- revisão de conceitos de grafos, BFS e TTL;
- discussão da adaptação da implementação de referência;
- revisão de casos de teste;

A solução foi estudada de forma incremental, com revisão da lógica de mapeamento, BFS, cálculo das distâncias e aplicação do TTL.

Os integrantes são responsáveis por compreender, explicar e justificar o funcionamento da solução apresentada.

## Referências

SEDGEWICK, Robert; WAYNE, Kevin. **Algorithms**. Addison-Wesley Professional, 2014.

PRINCETON UNIVERSITY. **Algorithms, 4th Edition**. Disponível em: https://algs4.cs.princeton.edu/home/

NICOLETTI, Maria do Carmo; HRUSCHKA JUNIOR, Estevam R. **Fundamentos da teoria dos grafos para computação**. 3. ed. LTC, 2017.

UVa Online Judge. **Problem 336 — A Node Too Far**.
