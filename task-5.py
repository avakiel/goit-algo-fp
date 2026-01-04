import uuid
import heapq
from collections import deque

import networkx as nx
import matplotlib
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
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, filename=None, title=None):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    if title:
        plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)

    if filename:
        plt.savefig(filename, dpi=150, bbox_inches="tight")
        print(f"Traversal visualization saved to {filename}")

    backend = matplotlib.get_backend()
    if backend.lower() != "agg":
        try:
            plt.show()
        except Exception:
            pass
    else:
        if not filename:
            filename = "tree_traversal.png"
            plt.savefig(filename, dpi=150, bbox_inches="tight")
            print(f"Traversal visualization saved to {filename}")

    plt.close()


def build_heap_tree(values, apply_heapify=True):
    if not values:
        return None

    data = list(values)
    if apply_heapify:
        heapq.heapify(data)

    nodes = [Node(value) for value in data]
    for i in range(len(nodes)):
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2
        if left_idx < len(nodes):
            nodes[i].left = nodes[left_idx]
        if right_idx < len(nodes):
            nodes[i].right = nodes[right_idx]

    return nodes[0]


def dfs_order(root):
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


def bfs_order(root):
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


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def generate_gradient(count, start_hex="#1b2a6b", end_hex="#9bd4ff"):
    if count <= 1:
        return [end_hex]

    start = hex_to_rgb(start_hex)
    end = hex_to_rgb(end_hex)
    colors = []
    for i in range(count):
        t = i / (count - 1)
        rgb = (
            int(start[0] + (end[0] - start[0]) * t),
            int(start[1] + (end[1] - start[1]) * t),
            int(start[2] + (end[2] - start[2]) * t),
        )
        colors.append(rgb_to_hex(rgb))
    return colors


def apply_traversal_colors(order):
    colors = generate_gradient(len(order))
    for node, color in zip(order, colors):
        node.color = color


def visualize_traversals(values, apply_heapify=True):
    root_dfs = build_heap_tree(values, apply_heapify=apply_heapify)
    if root_dfs is None:
        print("Heap is empty. Nothing to visualize.")
        return

    dfs_nodes = dfs_order(root_dfs)
    apply_traversal_colors(dfs_nodes)
    draw_tree(root_dfs, filename="heap_dfs.png", title="DFS Traversal")

    root_bfs = build_heap_tree(values, apply_heapify=apply_heapify)
    bfs_nodes = bfs_order(root_bfs)
    apply_traversal_colors(bfs_nodes)
    draw_tree(root_bfs, filename="heap_bfs.png", title="BFS Traversal")


if __name__ == "__main__":
    sample = [7, 3, 9, 1, 5, 8, 2]
    visualize_traversals(sample, apply_heapify=True)
