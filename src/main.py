import sys

from graph import Graph
from breadth_first_paths import BreadthFirstPaths


# Lê toda a entrada como números inteiros (lista de números)
dados = list(map(int, sys.stdin.read().split())) 

i = 0 
caso = 1


while True: 

    # 1. Número de conexões

    NC = dados[i]
    i += 1

    if NC == 0:
        break


    # 2. Leitura das conexões

    conexoes = []
    id_para_indice = {}

    for _ in range(NC):
        u = dados[i]
        v = dados[i + 1]
        i += 2

        conexoes.append((u, v))

        if u not in id_para_indice:
            id_para_indice[u] = len(id_para_indice)

        if v not in id_para_indice:
            id_para_indice[v] = len(id_para_indice)


    # 3. Construção do grafo

    V = len(id_para_indice)

    g = Graph(V)

    for u, v in conexoes:
        g.add_edge(
            id_para_indice[u],
            id_para_indice[v]
        )


    # 4. Consultas de TTL

    while True:

        origem = dados[i]
        ttl = dados[i + 1]
        i += 2

        if origem == 0 and ttl == 0:
            break


        # 5. Origem não existe

        if origem not in id_para_indice:

            nao_alcancaveis = V


        # 6. Origem existe

        else:

            origem_indice = id_para_indice[origem]

            bfs = BreadthFirstPaths(
                g,
                origem_indice
            )

            nao_alcancaveis = 0

            for v in range(g.V):

                if (
                    not bfs.has_path_to(v)
                    or bfs.dist_to[v] > ttl
                ):
                    nao_alcancaveis += 1

        # 7. Saída

        print(
            f"Case {caso}: {nao_alcancaveis} nodes not reachable "
            f"from node {origem} with TTL = {ttl}."
        )

        caso += 1