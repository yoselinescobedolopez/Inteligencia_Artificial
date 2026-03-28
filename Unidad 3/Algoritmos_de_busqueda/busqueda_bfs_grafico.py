from collections import deque
import networkx as nx
import matplotlib.pyplot as plt

grafo = {
    "Ana": ["Pedro", "Marta"],
    "Pedro": ["Juan", "Carlos"],
    "Marta": ["Luis"],
    "Juan": [],
    "Carlos": [],
    "Luis": []
}

def bfs_con_camino(inicio, objetivo):
    cola = deque([(inicio, [inicio])])
    visitados = set()

    while cola:
        persona, camino = cola.popleft()

        if persona == objetivo:
            print("Estudiante encontrado:", persona)
            print("Camino:", " -> ".join(camino))
            return camino 

        if persona not in visitados:
            visitados.add(persona)
            for vecino in grafo[persona]:
                cola.append((vecino, camino + [vecino]))

    print("Estudiante no encontrado")
    return None


def dibujar_grafo(grafo, camino=None):
    G = nx.DiGraph()

    # Agregar nodos y aristas
    for nodo in grafo:
        for vecino in grafo[nodo]:
            G.add_edge(nodo, vecino)

    pos = nx.spring_layout(G)

    
    nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2000, font_size=10)

    # Se resalta el camino con color rojo
    if camino:
        edges_camino = list(zip(camino, camino[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges_camino, edge_color="red", width=2)

    plt.title("Grafo con BFS")
    plt.show()



camino = bfs_con_camino("Ana", "Luis")
dibujar_grafo(grafo, camino)