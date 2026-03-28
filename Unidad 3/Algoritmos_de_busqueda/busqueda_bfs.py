from collections import deque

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
            return

        if persona not in visitados:
            visitados.add(persona)
            for vecino in grafo[persona]:
                cola.append((vecino, camino + [vecino]))

    print("Estudiante no encontrado")

bfs_con_camino("Ana", "Luis")