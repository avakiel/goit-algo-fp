import uuid
import heapq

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


def draw_tree(tree_root, filename=None):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    
    if filename:
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"Heap visualization saved to {filename}")
    
    backend = matplotlib.get_backend()
    if backend.lower() != 'agg':
        try:
            plt.show()
        except Exception:
            pass
    else:
        if not filename:
            filename = 'heap_visualization.png'
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            print(f"Heap visualization saved to {filename}")
    
    plt.close()


def build_heap_tree(heap):
    if not heap:
        return None

    nodes = [Node(value) for value in heap]
    for i in range(len(nodes)):
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2
        if left_idx < len(nodes):
            nodes[i].left = nodes[left_idx]
        if right_idx < len(nodes):
            nodes[i].right = nodes[right_idx]

    return nodes[0]


def visualize_heap(values, apply_heapify=True, filename='heap_visualization.png'):
    if not values:
        print("Heap is empty. Nothing to visualize.")
        return

    data = list(values)
    if apply_heapify:
        heapq.heapify(data)

    root = build_heap_tree(data)
    draw_tree(root, filename)


if __name__ == "__main__":
    sample = [7, 3, 9, 1, 5, 8, 2]
    visualize_heap(sample, apply_heapify=True)
