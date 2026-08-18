# Marco 1 - Modelagem 

## 1. Compreensão do problema

### Enunciado

O problema apresenta uma rede formada por estações ou nós conectados por linhas de comunicação. 

Uma **mensagem** é enviada a partir de um nó inicial e possui um valor de TTL (Time To Live). Cada vez que uma estação recebe essa mensagem e precisa restransmiti-la, o valor do TTL é decrementado em 1. Quando o limite do TTL é atingido, a mensagem não pode continuar sendo retransmitida.

Então, para cada consulta, o objetivo é determinar **quantos nós da rede não podem ser alcançados a partir do nó inicial, considerando o TTL informado.**

### Entrada

Cada configuração de rede começa com um valor `NC` (Acredito que seja *Network Connections*), que representa a quantidade de conexões existes naquela rede.

Em seguida, são fornecidos `NC` pares de inteiros positivos. Cada par representa dois nós conectados diretamente por uma linha de comunicação.

Depois da descrição da rede, são fornecidas consultas compostas por:

`nó inicial TTL`

Por exemplo:

`35 2`

significa que a mensagem parte do nó `35` com TTL inicial igual a `2`.

O par `0 0` encerra as consultas da rede atual. Um valor `NC = 0` encerra toda a entrada.

### Saída

Para cada consulta, deve ser informado o **número de nós que não podem ser alcançados** a partir do nó inicial com o TTL especificado.

A saída também apresenta o número do caso, o nó inicial e o TTL utilizado.

### Restrições

* Os identificadores dos nós utilizados nas conexões são inteiros positivos.
* Cada rede possui no máximo **30 nós**.
* Não existe mais de uma linha de comunicação direta entre o mesmo par de nós.
* Existem várias configurações de rede em uma mesma entrada.
* Cada rede pode possuir várias consultas.
* `0 0` encerra somente as consultas da rede atual.
* `NC = 0` encerra toda a entrada.

---

## 2. Abstração e modelagem

Um grafo pode ser representado formalmente por (G=(V,E)), sendo (V) o conjunto de vértices e (E) o conjunto de arestas.

### Vértices

Cada **vértice representa uma estação ou nó da rede**, como um computador ou outro equipamento capaz de receber e retransmitir mensagens.

Por exemplo, os identificadores `10`, `15`, `20` e `35` representam vértices diferentes.

### Arestas

Cada **aresta representa uma linha de comunicação direta entre duas estações da rede**.

Assim, uma entrada:

`15 35`

indica uma conexão direta entre os vértices `15` e `35`.

### Função da conexão

As arestas permitem que uma mensagem seja transmitida entre os nós conectados.

Quando um nó intermediário recebe a mensagem, ele pode retransmiti-la para outro nó conectado, desde que o limite definido pelo TTL ainda permita a retransmissão.

---

## 3. Classificação do grafo

### Não direcionado

O grafo é modelado como **não direcionado**, pois o enunciado apresenta pares de nós conectados por uma linha de comunicação e não determina uma origem e um destino fixos para cada conexão.

A direção que uma mensagem percorre durante uma consulta não transforma a aresta em uma aresta direcionada.

### Não ponderado

O grafo é **não ponderado**, pois nenhuma conexão possui custo, distância, tempo ou outro valor associado.

O **TTL não é um peso da aresta**. Ele é uma informação fornecida em cada consulta e está associado ao alcance da mensagem a partir do nó inicial.

### Sem arestas paralelas

O enunciado afirma explicitamente que não existe mais de uma linha de comunicação direta entre qualquer par de nós. Portanto, o grafo não possui arestas paralelas.

### Grafo simples

Na modelagem adotada, consideramos o grafo **simples**, pois não existem arestas paralelas e as conexões são tratadas entre estações distintas.

A definição utilizada na disciplina estabelece que um grafo simples não possui loops nem arestas paralelas.

**Observação:** o enunciado proíbe explicitamente arestas paralelas, mas não apresenta uma frase específica proibindo loops. Portanto, se essa questão for levantada durante a avaliação, é importante explicar que a modelagem considera as linhas de comunicação como conexões entre nós distintos.

### Bipartido

Não é possível afirmar que toda instância seja bipartida.

Todos os vértices representam o mesmo tipo de objeto — estações da rede — e o enunciado não estabelece uma divisão obrigatória dos vértices em dois conjuntos.

Portanto, a bipartição **não é uma propriedade garantida pelo problema**.

### Conectividade

Também não é possível afirmar que todas as redes sejam conexas.

O enunciado apenas informa quais conexões existem e não garante que todos os nós estejam ligados uns aos outros por alguma sequência de conexões.

Assim, dependendo da entrada, uma rede pode possuir regiões separadas.

### Classificação principal

A modelagem utilizada é, portanto, de um grafo:

**simples, não direcionado e não ponderado.**

---

## 4. Instância pequena

Para validar a modelagem, podemos utilizar uma rede com cinco nós.

### Conexões

`10 — 15`

`15 — 20`

`20 — 25`

`15 — 30`

Representação visual:

```text
10 — 15 — 20 — 25
      |
      30
```

### Consulta

`10 2`

O nó inicial é `10` e o TTL é `2`.

### Análise

A mensagem começa no nó `10`.

Com uma retransmissão, alcança:

`15`

Com a segunda retransmissão, alcança:

`20` e `30`

Para alcançar o nó `25`, seria necessária uma terceira retransmissão.

Portanto:

**Nós alcançáveis:** `10, 15, 20, 30`

**Nó não alcançável:** `25`

### Resultado esperado

Para essa consulta, existe:

**1 nó não alcançável.**

---

## 5. Hipótese inicial de solução

Uma estratégia inicial é começar pelo nó informado na consulta e explorar a rede progressivamente.

Primeiro são considerados os nós diretamente conectados ao nó inicial. Depois, são considerados os nós conectados a esses nós, avançando sucessivamente pela rede enquanto o limite correspondente ao TTL não for ultrapassado.

Durante esse processo, é necessário registrar quais nós já foram alcançados para evitar contá-los mais de uma vez.

Ao final, compara-se a quantidade de nós alcançados com a quantidade total de nós presentes na rede. A diferença corresponde ao número de nós não alcançáveis para aquela consulta.

Essa estratégia sugere uma exploração da rede **por níveis**, que posteriormente poderá ser relacionada à BFS quando esse algoritmo for estudado e formalizado na disciplina.

---

## Resumo da modelagem

* **Vértices:** estações/nós da rede.
* **Arestas:** linhas de comunicação direta.
* **Direcionamento:** não direcionado.
* **Peso:** não ponderado.
* **Arestas paralelas:** não existem.
* **TTL:** pertence à consulta/mensagem, não às arestas.
* **Objetivo:** contar os nós que não podem ser alcançados a partir de um nó inicial dentro do limite definido pelo TTL.
* **Hipótese de solução:** explorar os nós progressivamente por níveis até atingir o limite do TTL.


## 6. Referências Bibliográficas

1. SEDGEWICK, Robert; WAYNE, Kevin. Algorithms. Addison-wesley professional, 2014. Disponivel online: https://algs4.cs.princeton.edu/home/
2. NICOLETTI, Maria do Carmo; HRUSCHKA JUNIOR, Estevam R. Fundamentos da teoria dos grafos para computação. 3. ed. Rio de Janeiro: LTC, 2017.
3. Site de programação competitiva: https://onlinejudge.org/external/3/336.pdf - UVa - 336 A Node Too Far