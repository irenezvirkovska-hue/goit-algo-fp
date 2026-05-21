import heapq


def dijkstra(graph, start):
    """
    Алгоритм Дейкстри.
    Шукає найкоротші відстані від стартової вершини до всіх інших.
    """

    # Спочатку всі відстані нескінченні
    distances = {vertex: float("inf") for vertex in graph}

    # Відстань від старту до самого себе = 0
    distances[start] = 0

    # Бінарна купа: (поточна відстань, вершина)
    heap = [(0, start)]

    while heap:
        current_distance, current_vertex = heapq.heappop(heap)

        # Якщо цей запис уже застарів, пропускаємо
        if current_distance > distances[current_vertex]:
            continue

        # Перевіряємо сусідів поточної вершини
        for neighbor, weight in graph[current_vertex].items():
            new_distance = current_distance + weight

            # Якщо знайшли коротший шлях
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))

    return distances


# -------------------------------
# ТЕСТУВАННЯ
# -------------------------------

graph = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 8, "E": 10},
    "D": {"B": 5, "C": 8, "E": 2, "F": 6},
    "E": {"C": 10, "D": 2, "F": 3},
    "F": {"D": 6, "E": 3},
}

start_vertex = "A"

result = dijkstra(graph, start_vertex)

print(f"Найкоротші шляхи від вершини {start_vertex}:")

for vertex, distance in result.items():
    print(f"{start_vertex} -> {vertex}: {distance}")