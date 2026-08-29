import matplotlib.pyplot as plt
import networkx as nx

steps = []

def run_minmax(arr):
    """
    Runs Divide and Conquer MinMax on arr.
    Returns: (G, root_id, steps, maximum, minimum)
    """
    global steps
    steps = []
    
    G = nx.DiGraph()
    n = len(arr)
    if n == 0:
        return G, "", [], None, None
        
    root_id = f"[0:{n-1}]"
    
    def maxmin(i, j, parent=None, edge_label=""):
        node_id = f"[{i}:{j}]"
        
        if i == j:
            mx = mn = arr[i]
        elif j == i + 1:
            if arr[i] > arr[j]:
                mx, mn = arr[i], arr[j]
            else:
                mx, mn = arr[j], arr[i]
        else:
            mid = (i + j) // 2
            max1, min1 = maxmin(i, mid, node_id, "L")
            max2, min2 = maxmin(mid + 1, j, node_id, "R")
            mx = max(max1, max2)
            mn = min(min1, min2)
            
        sub_arr_str = str(arr[i:j+1])
        node_label = f"i={i}, j={j}\n{sub_arr_str}\nMin:{mn}, Max:{mx}"
        G.add_node(node_id, label=node_label, i=i, j=j, min=mn, max=mx, sub_arr=arr[i:j+1])
        
        if parent:
            G.add_edge(parent, node_id, label=edge_label)
            
        step_num = len(steps) + 1
        steps.append({
            "step": step_num,
            "i": i,
            "j": j,
            "sub_array": sub_arr_str,
            "min": mn,
            "max": mx
        })
        
        return mx, mn

    maximum, minimum = maxmin(0, n - 1)
    return G, root_id, steps, maximum, minimum


def hierarchy_pos(G, root, width=1.0, vert_gap=0.2, vert_loc=0, xcenter=0.5, pos=None):
    """Calculates top-down binary tree positions for NetworkX nodes."""
    if pos is None:
        pos = {root: (xcenter, vert_loc)}
    else:
        pos[root] = (xcenter, vert_loc)

    children = list(G.neighbors(root))
    if children:
        dx = width / len(children)
        next_x = xcenter - width / 2 + dx / 2
        for child in children:
            pos = hierarchy_pos(
                G,
                child,
                width=dx,
                vert_gap=vert_gap,
                vert_loc=vert_loc - vert_gap,
                xcenter=next_x,
                pos=pos,
            )
            next_x += dx
    return pos


def render_cyberpunk_tree(G, root_id, final_min, final_max):
    """
    Renders the recursion tree using Matplotlib styled with Blade Runner / Cyberpunk palette.
    """
    pos = hierarchy_pos(G, root_id)
    labels = nx.get_node_attributes(G, "label")
    edge_labels = nx.get_edge_attributes(G, "label")

    fig, ax = plt.subplots(figsize=(11, 7), facecolor='#080c0d')
    ax.set_facecolor('#080c0d')

    plt.title(
        f"DIVIDE & CONQUER MIN-MAX RECURSION TREE\nFINAL RESULT -> MINIMUM: {final_min}  |  MAXIMUM: {final_max}",
        fontsize=12,
        fontweight="bold",
        color='#83b389',
        fontfamily='monospace',
        pad=18
    )

    # Draw edges with Cyber Teal neon glow effect
    nx.draw_networkx_edges(
        G, pos,
        arrowstyle="-",
        edge_color="#4b9296",
        width=1.8,
        ax=ax
    )

    # Draw edge labels (L / R)
    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=edge_labels,
        font_color='#83b389',
        font_size=9,
        font_family='monospace',
        bbox=dict(boxstyle="square,pad=0.2", fc="#0e3e4a", ec="#215c6d", lw=1),
        ax=ax
    )

    # Draw node text cards
    for node, (x, y) in pos.items():
        is_root = (node == root_id)
        border_color = '#a80824' if is_root else '#3b6e4d'
        bg_color = '#14221c' if not is_root else '#1f1317'
        text_color = '#83b389' if not is_root else '#ff7b93'

        ax.text(
            x,
            y,
            labels[node],
            ha="center",
            va="center",
            fontsize=8.5,
            fontfamily="monospace",
            color=text_color,
            bbox=dict(
                boxstyle="round,pad=0.5",
                fc=bg_color,
                ec=border_color,
                lw=1.5
            )
        )

    plt.axis("off")
    plt.tight_layout()
    return fig
