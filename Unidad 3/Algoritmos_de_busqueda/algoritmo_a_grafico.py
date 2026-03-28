import heapq
import math
import networkx as nx
import matplotlib.pyplot as plt

# Grafo 
grafo = {
    "Entrada": [("Pasillo 1", 5), ("Pasillo 2", 7), ("Patio", 10)],
    "Pasillo 1": [("Aula 1", 10)],
    "Pasillo 2": [("Aula 2", 8)],
    "Patio": [("Biblioteca", 4)],
    "Aula 1": [("Cafetería", 5)],
    "Aula 2": [("Cafetería", 6)],
    "Biblioteca": [("Cafetería", 3)],
    "Cafetería": []
}


posiciones = {
    "Entrada": (0,0),
    "Pasillo 1": (5,0),
    "Pasillo 2": (7,0),
    "Patio": (0,10),
    "Aula 1": (15,0),
    "Aula 2": (15,5),
    "Biblioteca": (5,10),
    "Cafetería": (15,10)
}

def h(nodo):
    x1, y1 = posiciones[nodo]
    x2, y2 = posiciones["Cafetería"]
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)

# Algoritmo A*
def a_star(inicio, objetivo):
    cola = [(0 + h(inicio), 0, inicio, [inicio])]  
    visitados = set()
    
    while cola:
        f, g, nodo, camino = heapq.heappop(cola)
        
        if nodo == objetivo:
            print("Ruta encontrada:", camino)
            print("Distancia total:", g, "metros")
            return camino
        
        if nodo in visitados:
            continue
        visitados.add(nodo)
        
        for vecino, costo in grafo[nodo]:
            nuevo_g = g + costo
            nuevo_f = nuevo_g + h(vecino)
            heapq.heappush(cola, (nuevo_f, nuevo_g, vecino, camino + [vecino]))

# Ejecuta
ruta = a_star("Entrada", "Cafetería")

# Dibuja el grafo formado
G = nx.DiGraph()
for nodo in grafo:
    for vecino, costo in grafo[nodo]:
        G.add_edge(nodo, vecino, weight=costo)

pos = posiciones

nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2000, font_size=10)

edge_labels = {(u,v): d["weight"] for u,v,d in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

# Se resalta la ruta seguida en rojo
if ruta:
    edges_ruta = list(zip(ruta, ruta[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=edges_ruta, edge_color="red", width=3)

plt.title("Ruta más corta con A* hacia la Cafetería")
plt.show()