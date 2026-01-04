import matplotlib
import matplotlib.pyplot as plt
import numpy as np


def get_square_corners(x, y, size, angle):
    cos_a = np.cos(angle)
    sin_a = np.sin(angle)
    
    corners = np.array([
        [0, 0],
        [size, 0],
        [size, size],
        [0, size]
    ])
    
    rotated = np.array([
        [c[0] * cos_a - c[1] * sin_a + x,
         c[0] * sin_a + c[1] * cos_a + y]
        for c in corners
    ])
    
    return rotated


def draw_square(ax, corners):
    corners_closed = np.vstack([corners, corners[0]])
    ax.plot(corners_closed[:, 0], corners_closed[:, 1], 'r-', linewidth=0.5)


def pythagorean_tree(ax, x, y, size, angle, level):
    if level == 0:
        return
    
    corners = get_square_corners(x, y, size, angle)
    draw_square(ax, corners)

    p0, p1, p2, p3 = corners
    top_edge = p2 - p3
    edge_len = np.linalg.norm(top_edge)
    if edge_len == 0:
        return

    top_mid = (p2 + p3) / 2
    outward = np.array([-top_edge[1], top_edge[0]]) / edge_len
    apex = top_mid + outward * (edge_len / 2)

    left_base = apex - p3
    left_size = np.linalg.norm(left_base)
    left_angle = np.arctan2(left_base[1], left_base[0])

    right_base = p2 - apex
    right_size = np.linalg.norm(right_base)
    right_angle = np.arctan2(right_base[1], right_base[0])

    pythagorean_tree(ax, p3[0], p3[1], left_size, left_angle, level - 1)
    pythagorean_tree(ax, apex[0], apex[1], right_size, right_angle, level - 1)


def create_pythagorean_tree(recursion_level):
    fig, ax = plt.subplots(1, 1, figsize=(10, 10))
    ax.set_aspect('equal')
    ax.axis('off')
    
    initial_size = 1.5
    start_x = -initial_size / 2
    start_y = 0
    start_angle = 0
    
    pythagorean_tree(ax, start_x, start_y, initial_size, start_angle, recursion_level)
    
    ax.set_xlim(-8, 8)
    ax.set_ylim(-1, 12)
    ax.set_title(f'Pythagorean Tree (Recursion Level: {recursion_level})')
    
    plt.tight_layout()
    
    filename = f'pythagorean_tree_level_{recursion_level}.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    print(f"Fractal saved to {filename}")
    
    backend = matplotlib.get_backend()
    if backend.lower() != 'agg':
        try:
            plt.show()
        except Exception:
            pass
    else:
        print("No interactive display available. Image saved to file.")
    
    plt.close()


if __name__ == "__main__":
    try:
        level = int(input("Enter recursion level (any non-negative integer): "))
        if level < 0:
            print("Recursion level must be non-negative. Using default level 5.")
            level = 5
        elif level == 0:
            print("Level 0 will show only the base square.")
        elif level < 5:
            print(f"Level {level} will show a simple tree structure.")
        elif level > 10:
            print(f"Level {level} will create a detailed tree (may take longer to render).")
    except ValueError:
        print("Invalid input. Using default recursion level 5.")
        level = 5
    
    create_pythagorean_tree(level)
