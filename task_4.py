import uuid

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Додатковий аргумент для зберігання кольору вузла
        self.id = str(uuid.uuid4())  # Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)  # Використання id та збереження значення вузла

        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}  # Використовуйте значення вузла для міток

    plt.figure(figsize=(8, 5))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors
    )
    plt.show()


# Створення дерева
# root = Node(0)
# root.left = Node(4)
# root.left.left = Node(5)
# root.left.right = Node(10)
# root.right = Node(1)
# root.right.left = Node(3)
# draw_tree(root)

# Відображення дерева
# draw_tree(root)



# Функція створює дерево з масиву бінарної купи
def build_heap_tree(heap, index=0):
    """
    heap - список, який представляє бінарну купу
    index - поточний індекс елемента

    Наприклад:
    [100, 50, 90, 20, 40, 70, 80]

    Формули:
    лівий нащадок = 2 * i + 1
    правий нащадок = 2 * i + 2
    """

    # Якщо індекс виходить за межі списку,
    # значить такого вузла не існує
    if index >= len(heap):
        return None

    # Створюємо поточний вузол
    node = Node(heap[index])

    # Рекурсивно створюємо лівого нащадка
    left_child = build_heap_tree(heap, 2 * index + 1)

    # Рекурсивно створюємо правого нащадка
    right_child = build_heap_tree(heap, 2 * index + 2)

    # Якщо лівий нащадок існує - підключаємо його
    if left_child is not None:
        node.left = left_child

    # Якщо правий нащадок існує - підключаємо його
    if right_child is not None:
        node.right = right_child

    # Повертаємо готовий вузол
    return node


# -------------------------------
# ТЕСТУВАННЯ
# -------------------------------

# Приклад бінарної купи
heap = [100, 50, 90, 20, 40, 70, 80, 10]

# Створюємо дерево з купи
root = build_heap_tree(heap)

# Візуалізуємо дерево
draw_tree(root)