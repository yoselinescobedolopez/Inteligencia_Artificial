import heapq
import math

# distancia en metros
grafo = {
    "Entrada": [("Pasillo 1", 5), ("Pasillo 2", 7), ("Patio", 10)],
    "Pasillo 1": [("Aula 101", 10)],
    "Pasillo 2": [("Aula 102", 8)],
    "Patio": [("Biblioteca", 4)],
    "Aula 101": [("Cafetería", 5)],
    "Aula 102": [("Cafetería", 6)],
    "Biblioteca": [("Cafetería", 3)],
    "Cafetería": []
}

# Posiciones aproximadas 
posiciones = {
    "Entrada": (0,0),
    "Pasillo 1": (5,0),
    "Pasillo 2": (7,0),
    "Patio": (0,10),
    "Aula 101": (15,0),
    "Aula 102": (15,5),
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
    
    while cola:
        f, g, nodo, camino = heapq.heappop(cola)
        
        if nodo == objetivo:
            print("Ruta encontrada:", camino)
            print("Distancia total:", g, "metros")
            return camino
        
        for vecino, costo in grafo[nodo]:
            nuevo_g = g + costo
            nuevo_f = nuevo_g + h(vecino)
            heapq.heappush(cola, (nuevo_f, nuevo_g, vecino, camino + [vecino]))

# Buscar ruta desde Entrada a Cafetería
a_star("Entrada", "Cafetería")