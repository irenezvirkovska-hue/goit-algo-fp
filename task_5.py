import uuid
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        spacing = 2 / (layer + 1)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            pos[node.left.id] = (x - spacing, y - 1)
            add_edges(graph, node.left, pos, x - spacing, y - 1, layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            pos[node.right.id] = (x + spacing, y - 1)
            add_edges(graph, node.right, pos, x + spacing, y - 1, layer + 1)

    return graph


def draw_tree(tree_root, title="Бінарне дерево"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(12, 7))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        font_size=12,
        font_weight="bold"
    )
    plt.title(title)
    plt.show()


def generate_color(step, total_steps):
    if total_steps <= 1:
        intensity = 255
    else:
        intensity = int(50 + (205 * step / (total_steps - 1)))

    return f"#{intensity:02x}{intensity:02x}ff"


def reset_colors(root):
    if root is None:
        return

    stack = [root]

    while stack:
        node = stack.pop()
        node.color = "skyblue"

        if node.right:
            stack.append(node.right)

        if node.left:
            stack.append(node.left)


def dfs_traversal(root):
    if root is None:
        return []

    order = []
    stack = [root]

    while stack:
        node = stack.pop()
        order.append(node)

        if node.right:
            stack.append(node.right)

        if node.left:
            stack.append(node.left)

    return order


def bfs_traversal(root):
    if root is None:
        return []

    order = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        order.append(node)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return order


def visualize_traversal(root, traversal_type):
    reset_colors(root)

    if traversal_type == "DFS":
        traversal_order = dfs_traversal(root)
        title = "DFS - обхід у глибину"
    else:
        traversal_order = bfs_traversal(root)
        title = "BFS - обхід у ширину"

    total_steps = len(traversal_order)

    for step, node in enumerate(traversal_order):
        node.color = generate_color(step, total_steps)

    draw_tree(root, title)


def build_heap_tree(heap, index=0):
    if index >= len(heap):
        return None

    node = Node(heap[index])

    node.left = build_heap_tree(heap, 2 * index + 1)
    node.right = build_heap_tree(heap, 2 * index + 2)

    return node


heap = [100, 50, 90, 20, 40, 70, 80, 10]

root = build_heap_tree(heap)

visualize_traversal(root, "DFS")
visualize_traversal(root, "BFS")