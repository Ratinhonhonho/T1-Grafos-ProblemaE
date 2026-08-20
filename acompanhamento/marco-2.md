# Marco 2 — Representação Computacional

## 1. Representação Computacional Escolhida

Para representar computacionalmente o grafo do problema, foi escolhida uma **lista de adjacência**.

Na lista de adjacência, cada vértice possui uma lista contendo os seus vértices vizinhos. Essa representação é adequada ao problema porque, durante a busca, será necessário descobrir repetidamente quais nós estão diretamente conectados ao nó que está sendo analisado.

Uma matriz de adjacência também poderia representar corretamente o grafo. Porém, considerando o limite de 30 vértices, uma matriz poderia possuir:

$$
30 \times 30 = 900
$$

posições, independentemente da quantidade real de conexões existentes.

Na lista de adjacência, os vizinhos de cada vértice ficam armazenados diretamente, tornando mais simples a exploração das conexões da rede.

Outra possibilidade seria uma representação implícita. Porém, nesse problema as conexões são fornecidas explicitamente na entrada e não existe uma regra geral que permita calcular automaticamente os vizinhos de cada nó. Por isso, a lista de adjacência é a representação mais adequada.

---

## 2. Mapeamento dos Vértices

Os identificadores dos nós fornecidos na entrada não precisam estar em uma sequência iniciada em zero.

Na instância pequena utilizada no Marco 1, temos os nós:

```text
10, 15, 20, 25, 30
```

Mesmo que o maior identificador seja `30`, existem apenas cinco vértices.

Para evitar posições desnecessárias na estrutura, os identificadores originais podem ser mapeados para índices internos entre `0` e `V-1`.

O mapeamento utilizado na instância é:

```text
10 → 0
15 → 1
20 → 2
25 → 3
30 → 4
```

Assim, o computador utiliza somente cinco índices para representar os cinco vértices existentes.

---

## 3. Leitura da Entrada e Construção do Grafo

A instância pequena utilizada para validar a representação é:

```text
4
10 15
15 20
20 25
15 30
10 2
0 0
0
```

O primeiro valor:

```text
4
```

representa `NC`, ou seja, a quantidade de conexões da rede.

Em seguida, são lidos quatro pares:

```text
10 15
15 20
20 25
15 30
```

Cada par representa uma aresta entre dois nós.

Como o grafo é não direcionado, cada conexão deve aparecer na lista de adjacência dos dois vértices envolvidos.

Após o mapeamento, as conexões são transformadas em:

```text
0 — 1
1 — 2
2 — 3
1 — 4
```

A lista de adjacência resultante é:

```text
0: 1
1: 0, 2, 4
2: 1, 3
3: 2
4: 1
```

Depois das quatro conexões, a entrada:

```text
10 2
```

não representa uma nova aresta.

Ela representa uma consulta em que:

* o nó inicial é `10`;
* o TTL inicial é `2`.

Como o nó `10` foi mapeado para o índice `0`, uma futura busca pelo grafo começaria internamente pelo vértice `0`.

O par:

```text
0 0
```

encerra as consultas da rede atual.

O valor:

```text
0
```

encerra toda a entrada.

---

## 4. Medidas Estruturais

A instância gráfica correspondente é:

```text
10 — 15 — 20 — 25
      |
      30
```

Internamente:

```text
0 — 1 — 2 — 3
    |
    4
```

### Ordem

A ordem do grafo corresponde à quantidade de vértices.

$$
|V| = 5
$$

Portanto:

**Ordem = 5**

### Tamanho

O tamanho do grafo corresponde à quantidade de arestas.

$$
|E| = 4
$$

Portanto:

**Tamanho = 4**

### Grau dos vértices

A lista de adjacência é:

```text
0: 1
1: 0, 2, 4
2: 1, 3
3: 2
4: 1
```

Portanto:

```text
d(0) = 1
d(1) = 3
d(2) = 2
d(3) = 1
d(4) = 1
```

A soma dos graus é:

$$
1 + 3 + 2 + 1 + 1 = 8
$$

Como existem quatro arestas:

$$
2|E| = 2 \times 4 = 8
$$

Logo, a soma dos graus é compatível com a quantidade de arestas da instância.

### Grau médio

O grau médio é calculado por:

$$
\bar{d} = \frac{2|E|}{|V|}
$$

Substituindo:

$$
\bar{d} = \frac{2 \times 4}{5}
$$

$$
\bar{d} = \frac{8}{5}
$$

$$
\bar{d} = 1{,}6
$$

Portanto:

**Grau médio = 1,6**

### Densidade

O número máximo possível de arestas para um grafo simples não direcionado com cinco vértices é:

$$
E_{max} = \frac{|V|(|V|-1)}{2}
$$

Substituindo:

$$
E_{max} = \frac{5(5-1)}{2}
$$

$$
E_{max} = \frac{5 \times 4}{2}
$$

$$
E_{max} = 10
$$

Como a instância possui quatro arestas, a densidade é:

$$
\rho = \frac{|E|}{E_{max}}
$$

Substituindo:

$$
\rho = \frac{4}{10}
$$

$$
\rho = 0{,}4
$$

Portanto:

**Densidade = 0,4**

A instância possui apenas 4 das 10 conexões possíveis e pode ser considerada relativamente esparsa.

---

## 5. Validação da Representação e Relação com o TTL

A representação computacional foi validada comparando a lista de adjacência com a instância criada no Marco 1.

As conexões originais são:

```text
10 — 15
15 — 20
20 — 25
15 — 30
```

Após o mapeamento:

```text
0 — 1
1 — 2
2 — 3
1 — 4
```

Essas quatro conexões aparecem corretamente na lista:

```text
0: 1
1: 0, 2, 4
2: 1, 3
3: 2
4: 1
```

A validação também pode ser feita pelas medidas estruturais:

* 5 vértices na instância correspondem a 5 índices internos;
* 4 conexões correspondem a 4 arestas;
* os graus obtidos pela lista coincidem com a representação gráfica;
* a soma dos graus é 8, igual a:

$$
2 \times |E|
$$

Como:

$$
2 \times 4 = 8
$$

a representação está consistente.

Portanto, a lista de adjacência representa corretamente a instância definida no Marco 1.

### Relação com o TTL

O TTL não é armazenado na lista de adjacência.

A lista contém apenas as conexões entre os vértices.

O TTL é uma informação da consulta e será utilizado posteriormente durante a busca pelo grafo.

Para a consulta:

```text
10 2
```

como:

```text
10 → 0
```

a exploração começa no vértice `0` com TTL igual a 2.

A ideia pode ser visualizada por níveis:

```text
Nível 0
0        TTL 2

Nível 1
1        TTL 1

Nível 2
2, 4     TTL 0
```

O vértice `3` estaria em um nível posterior e, portanto, não seria alcançado com TTL igual a 2.

Durante a busca também será necessário controlar os vértices já visitados, evitando processar novamente um nó já alcançado.

Essa lógica será aprofundada posteriormente na aplicação da busca em largura.

---

## 6. Referências Bibliográficas

1. SEDGEWICK, Robert; WAYNE, Kevin. *Algorithms*. Addison-Wesley Professional, 2014. Disponível online: https://algs4.cs.princeton.edu/home/

2. NICOLETTI, Maria do Carmo; HRUSCHKA JUNIOR, Estevam R. *Fundamentos da teoria dos grafos para computação*. 3. ed. Rio de Janeiro: LTC, 2017.

3. UVa Online Judge. *336 - A Node Too Far*. Disponível em: https://onlinejudge.org/external/3/336.pdf
