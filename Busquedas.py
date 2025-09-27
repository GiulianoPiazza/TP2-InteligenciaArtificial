#Giuliano Piazza
#Legajo: VINFO13224

import random
from collections import deque
import heapq

B = 10.0  # Posición inicial del brazo
paso = 0.1  # Desplazamiento en cm
# Objetivo aleatorio desplazado hasta 20 cm izq/der
A = B + random.choice([-1, 1]) * random.randint(1, 200) * paso  

print(f"Posición inicial (B): {B}")
print(f"Posición objetivo (A): {A:.1f}\n")


# 1. Búsqueda Exhaustiva (BFS)

def busqueda_exhaustiva(B, A, paso):
    visitados = set()
    cola = deque([(B, [B])])  # (posición, camino)
    nodos_recorridos = []

    while cola:
        pos, camino = cola.popleft()
        nodos_recorridos.append(pos)

        if abs(pos - A) < 1e-6:  # encontrado
            return camino, nodos_recorridos

        # Generar siguientes movimientos (izquierda y derecha)
        for movimiento in [-paso, paso]:
            nuevo = round(pos + movimiento, 1)
            if nuevo not in visitados:
                visitados.add(nuevo)
                cola.append((nuevo, camino + [nuevo]))

    return None, nodos_recorridos

camino_exhaustivo, nodos_exhaustivos = busqueda_exhaustiva(B, A, paso)
print("=== BÚSQUEDA EXHAUSTIVA (BFS) ===")
print("Nodos recorridos:", nodos_exhaustivos)
print("Camino encontrado:", camino_exhaustivo, "\n")


# 2. Búsqueda Heurística (A*)
def heuristica(pos, A):
    return abs(pos - A)

def busqueda_A_estrella(B, A, paso):
    visitados = set()
    cola = []
    heapq.heappush(cola, (heuristica(B, A), 0, B, [B]))  # (f, g, posición, camino)
    nodos_recorridos = []

    while cola:
        f, g, pos, camino = heapq.heappop(cola)
        nodos_recorridos.append(pos)

        if abs(pos - A) < 1e-6:  # encontrado
            return camino, nodos_recorridos

        if pos in visitados:
            continue
        visitados.add(pos)

        # Generar siguientes movimientos
        for movimiento in [-paso, paso]:
            nuevo = round(pos + movimiento, 1)
            if nuevo not in visitados:
                nuevo_g = g + 1
                nuevo_f = nuevo_g + heuristica(nuevo, A)
                heapq.heappush(cola, (nuevo_f, nuevo_g, nuevo, camino + [nuevo]))

    return None, nodos_recorridos

camino_aestrella, nodos_aestrella = busqueda_A_estrella(B, A, paso)
print("=== BÚSQUEDA HEURÍSTICA (A*) ===")
print("Nodos recorridos:", nodos_aestrella)
print("Camino encontrado:", camino_aestrella)
