import matplotlib.pyplot as plt
import networkx as nx
import random
import string
import sys
import time
import tracemalloc
from time import perf_counter

# Increase recursion limit for deep recursion tests
sys.setrecursionlimit(300000)

# --- EXPERIMENT 1: MINMAX ---
steps_minmax = []

def run_minmax(arr):
    """
    Runs Divide and Conquer MinMax on arr.
    Returns: (G, root_id, steps, maximum, minimum)
    """
    global steps_minmax
    steps_minmax = []
    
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
            
        step_num = len(steps_minmax) + 1
        steps_minmax.append({
            "step": step_num,
            "i": i,
            "j": j,
            "sub_array": sub_arr_str,
            "min": mn,
            "max": mx
        })
        
        return mx, mn

    maximum, minimum = maxmin(0, n - 1)
    return G, root_id, steps_minmax, maximum, minimum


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

    nx.draw_networkx_edges(
        G, pos,
        arrowstyle="-",
        edge_color="#4b9296",
        width=1.8,
        ax=ax
    )

    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=edge_labels,
        font_color='#83b389',
        font_size=9,
        font_family='monospace',
        bbox=dict(boxstyle="square,pad=0.2", fc="#0e3e4a", ec="#215c6d", lw=1),
        ax=ax
    )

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


# --- EXPERIMENT 2: MERGE SORT & QUICK SORT TRACES ---

def run_mergesort_trace(input_elements):
    """
    Executes Merge Sort with partition state tracking matching PDF implementation.
    Returns: (sorted_array, trace_lines)
    """
    a = list(input_elements)
    b = [None] * len(a)
    trace_lines = []

    def format_partitioned_array(low, mid, high):
        formatted = []
        for idx, val in enumerate(a):
            formatted.append(str(val))
            if (idx == mid or idx == high) and idx != len(a) - 1:
                formatted.append("|")
        return " ".join(formatted)

    def merge(low, mid, high):
        nonlocal a, b
        h = low
        j = mid + 1
        i = low

        while h <= mid and j <= high:
            if a[h] <= a[j]:
                b[i] = a[h]
                h += 1
            else:
                b[i] = a[j]
                j += 1
            i += 1

        if h > mid:
            for k in range(j, high + 1):
                b[i] = a[k]
                i += 1
        else:
            for k in range(h, mid + 1):
                b[i] = a[k]
                i += 1

        for k in range(low, high + 1):
            a[k] = b[k]

        trace_lines.append(format_partitioned_array(low, mid, high))

    def merge_sort(low, high):
        if low < high:
            mid = (low + high) // 2
            trace_lines.append(format_partitioned_array(low, mid, high))
            merge_sort(low, mid)
            merge_sort(mid + 1, high)
            merge(low, mid, high)

    if len(a) > 0:
        merge_sort(0, len(a) - 1)

    return a, trace_lines


def run_quicksort_trace(input_elements):
    """
    Executes Quick Sort with pivot & boundary tracking matching PDF implementation (descending sort).
    Returns: (sorted_array, trace_steps)
    """
    arr = list(input_elements)
    trace_steps = []

    def format_list(pivot_idx=-1, low=-1, high=-1):
        items = []
        for idx, val in enumerate(arr):
            if pivot_idx != -1 and idx == low and pivot_idx == low:
                items.append("[]")
            if idx == pivot_idx:
                items.append(f"[{val}]")
            else:
                items.append(str(val))
            if pivot_idx != -1 and idx == high and pivot_idx == high:
                items.append("[]")
        return "[" + ", ".join(items) + "]"

    def partition(low, high):
        try:
            pivot = float(arr[high]) if isinstance(arr[high], (int, float, str)) and str(arr[high]).replace('-', '').replace('.', '').isdigit() else arr[high]
        except ValueError:
            pivot = arr[high]

        i = low - 1

        for j in range(low, high):
            try:
                val_j = float(arr[j]) if str(arr[j]).replace('-', '').replace('.', '').isdigit() else arr[j]
                val_pivot = float(pivot) if str(pivot).replace('-', '').replace('.', '').isdigit() else pivot
                cond = val_j > val_pivot
            except ValueError:
                cond = str(arr[j]) > str(pivot)

            if cond:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def quick_sort(low, high):
        if low < high:
            pivot_idx = partition(low, high)
            trace_steps.append({
                "array_snapshot": format_list(pivot_idx, low, high),
                "pivot_val": str(arr[pivot_idx]),
                "pivot_idx": pivot_idx
            })
            quick_sort(low, pivot_idx - 1)
            quick_sort(pivot_idx + 1, high)

    trace_steps.append({
        "array_snapshot": format_list(),
        "pivot_val": "Initial",
        "pivot_idx": -1
    })

    if len(arr) > 0:
        quick_sort(0, len(arr) - 1)

    return arr, trace_steps


# --- EXPERIMENT 2: RECURSION TREES FOR MERGE SORT & QUICK SORT ---

node_counter = 0

def run_mergesort_tree(input_elements):
    """
    Constructs the Merge Sort Recursion Tree as a NetworkX DiGraph.
    Returns: (G, root_id, sorted_array)
    """
    global node_counter
    node_counter = 0
    G = nx.DiGraph()
    arr = list(input_elements)
    n = len(arr)

    if n == 0:
        return G, "", []

    def merge_sub(l_arr, r_arr):
        merged = []
        i = j = 0
        while i < len(l_arr) and j < len(r_arr):
            if str(l_arr[i]) <= str(r_arr[j]):
                merged.append(l_arr[i])
                i += 1
            else:
                merged.append(r_arr[j])
                j += 1
        merged.extend(l_arr[i:])
        merged.extend(r_arr[j:])
        return merged

    def ms_recurse(sub, low, high, parent=None, edge_label=""):
        global node_counter
        node_counter += 1
        curr_id = f"MS_{low}_{high}_{node_counter}"

        if len(sub) <= 1:
            label = f"[{low}:{high}]\nSub: {sub}"
            G.add_node(curr_id, label=label)
            if parent:
                G.add_edge(parent, curr_id, label=edge_label)
            return curr_id, sub

        mid = (low + high) // 2
        left_sub = sub[:len(sub)//2]
        right_sub = sub[len(sub)//2:]

        # Add parent node first
        label = f"[{low}:{high}]\nSub: {sub}"
        G.add_node(curr_id, label=label)
        if parent:
            G.add_edge(parent, curr_id, label=edge_label)

        l_id, sorted_l = ms_recurse(left_sub, low, mid, curr_id, "L")
        r_id, sorted_r = ms_recurse(right_sub, mid + 1, high, curr_id, "R")

        sorted_res = merge_sub(sorted_l, sorted_r)
        
        # Update label with merged result
        G.nodes[curr_id]['label'] = f"[{low}:{high}]\n{sub}\nMerged: {sorted_res}"
        return curr_id, sorted_res

    root_id, final_sorted = ms_recurse(arr, 0, n - 1)
    return G, root_id, final_sorted


def run_quicksort_tree(input_elements):
    """
    Constructs the Quick Sort Recursion Tree as a NetworkX DiGraph.
    Returns: (G, root_id, sorted_array)
    """
    global node_counter
    node_counter = 0
    G = nx.DiGraph()
    arr = list(input_elements)
    n = len(arr)

    if n == 0:
        return G, "", []

    def qs_recurse(sub, low, high, parent=None, edge_label=""):
        global node_counter
        node_counter += 1
        curr_id = f"QS_{low}_{high}_{node_counter}"

        if len(sub) <= 1:
            label = f"[{low}:{high}]\nSub: {sub}"
            G.add_node(curr_id, label=label)
            if parent:
                G.add_edge(parent, curr_id, label=edge_label)
            return curr_id, sub

        pivot = sub[-1]
        left_part = [x for x in sub[:-1] if str(x) >= str(pivot)] # Descending order matching PDF
        right_part = [x for x in sub[:-1] if str(x) < str(pivot)]

        label = f"[{low}:{high}]\nPivot: {pivot}\nSub: {sub}"
        G.add_node(curr_id, label=label)
        if parent:
            G.add_edge(parent, curr_id, label=edge_label)

        sorted_l = []
        sorted_r = []

        if left_part:
            l_id, sorted_l = qs_recurse(left_part, low, low + len(left_part) - 1, curr_id, "L")
        if right_part:
            r_id, sorted_r = qs_recurse(right_part, low + len(left_part) + 1, high, curr_id, "R")

        sorted_res = sorted_l + [pivot] + sorted_r
        G.nodes[curr_id]['label'] = f"[{low}:{high}]\nPivot: {pivot}\nResult: {sorted_res}"
        return curr_id, sorted_res

    root_id, final_sorted = qs_recurse(arr, 0, n - 1)
    return G, root_id, final_sorted


def render_cyberpunk_sort_tree(G, root_id, title_text):
    """
    Renders any recursion tree (Merge Sort / Quick Sort) using Matplotlib styled with Cyberpunk palette.
    """
    if not root_id or len(G) == 0:
        fig, ax = plt.subplots(figsize=(6, 3), facecolor='#080c0d')
        ax.set_facecolor('#080c0d')
        ax.text(0.5, 0.5, "Empty Tree", color='#83b389', ha='center', va='center')
        plt.axis("off")
        return fig

    pos = hierarchy_pos(G, root_id)
    labels = nx.get_node_attributes(G, "label")
    edge_labels = nx.get_edge_attributes(G, "label")

    fig, ax = plt.subplots(figsize=(11, 7), facecolor='#080c0d')
    ax.set_facecolor('#080c0d')

    plt.title(
        title_text,
        fontsize=12,
        fontweight="bold",
        color='#83b389',
        fontfamily='monospace',
        pad=18
    )

    nx.draw_networkx_edges(
        G, pos,
        arrowstyle="-",
        edge_color="#4b9296",
        width=1.8,
        ax=ax
    )

    if edge_labels:
        nx.draw_networkx_edge_labels(
            G, pos,
            edge_labels=edge_labels,
            font_color='#83b389',
            font_size=9,
            font_family='monospace',
            bbox=dict(boxstyle="square,pad=0.2", fc="#0e3e4a", ec="#215c6d", lw=1),
            ax=ax
        )

    for node, (x, y) in pos.items():
        is_root = (node == root_id)
        border_color = '#a80824' if is_root else '#3b6e4d'
        bg_color = '#1f1317' if is_root else '#14221c'
        text_color = '#ff7b93' if is_root else '#83b389'

        ax.text(
            x,
            y,
            labels[node],
            ha="center",
            va="center",
            fontsize=8.0,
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


# --- BENCHMARKING GENERATOR & RUNNER ---

def generate_benchmark_data(data_type, n):
    """
    Generates dataset matching the PDF benchmark specs:
    - Integers: random int 1000..9999 (or -10000..10000)
    - Floats: round(random.uniform(0, 10000), 4)
    - Alphabets: random letter choice
    - Strings: random string length 3..8
    """
    random.seed(42 + n)
    if data_type == "Integers":
        return [random.randint(1000, 9999) for _ in range(n)]
    elif data_type == "Floats":
        return [round(random.uniform(0, 10000), 4) for _ in range(n)]
    elif data_type == "Alphabets":
        return [random.choice(string.ascii_letters) for _ in range(n)]
    elif data_type == "Strings":
        return [
            "".join(random.choices(string.ascii_lowercase, k=random.randint(3, 8)))
            for _ in range(n)
        ]
    return []


def merge_sort_pure(a):
    """Pure divide & conquer merge sort implementation for benchmarking."""
    if len(a) <= 1:
        return a
    m = len(a) // 2
    l, r = merge_sort_pure(a[:m]), merge_sort_pure(a[m:])
    out = []
    i = j = 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            out.append(l[i])
            i += 1
        else:
            out.append(r[j])
            j += 1
    out.extend(l[i:])
    out.extend(r[j:])
    return out


def quick_sort_pure(arr, low, high):
    """Pure in-place quick sort implementation for benchmarking."""
    if low < high:
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] >= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        p = i + 1
        quick_sort_pure(arr, low, p - 1)
        quick_sort_pure(arr, p + 1, high)


def run_benchmarks(sizes=[1000, 2500, 5000, 7500, 10000], types=["Integers", "Floats", "Alphabets", "Strings"]):
    """
    Runs benchmarking for Merge Sort and Quick Sort measuring Time (s) and Peak Memory (KiB).
    Returns dict structure with results.
    """
    results = {
        "Merge Sort": {"time": {}, "memory": {}},
        "Quick Sort": {"time": {}, "memory": {}}
    }

    for t in types:
        results["Merge Sort"]["time"][t] = {}
        results["Merge Sort"]["memory"][t] = {}
        results["Quick Sort"]["time"][t] = {}
        results["Quick Sort"]["memory"][t] = {}

        for n in sizes:
            data = generate_benchmark_data(t, n)

            # Benchmark Merge Sort (Time & Memory)
            tracemalloc.start()
            s_time = perf_counter()
            _ = merge_sort_pure(list(data))
            e_time = perf_counter()
            _, peak_mem = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            results["Merge Sort"]["time"][t][n] = e_time - s_time
            results["Merge Sort"]["memory"][t][n] = peak_mem / 1024.0

            # Benchmark Quick Sort (Time & Memory)
            qs_data = list(data)
            tracemalloc.start()
            s_time = perf_counter()
            quick_sort_pure(qs_data, 0, len(qs_data) - 1)
            e_time = perf_counter()
            _, peak_mem = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            results["Quick Sort"]["time"][t][n] = e_time - s_time
            results["Quick Sort"]["memory"][t][n] = peak_mem / 1024.0

    return results


def render_benchmark_charts(results, selected_data_type):
    """
    Renders 2 Cyberpunk-styled comparison line charts for Time (seconds) and Space (KiB).
    """
    sizes = sorted(list(results["Merge Sort"]["time"][selected_data_type].keys()))
    
    ms_times = [results["Merge Sort"]["time"][selected_data_type][n] for n in sizes]
    qs_times = [results["Quick Sort"]["time"][selected_data_type][n] for n in sizes]

    ms_mems = [results["Merge Sort"]["memory"][selected_data_type][n] for n in sizes]
    qs_mems = [results["Quick Sort"]["memory"][selected_data_type][n] for n in sizes]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5), facecolor='#080c0d')
    ax1.set_facecolor('#0d1618')
    ax2.set_facecolor('#0d1618')

    # CHART 1: EXECUTION TIME (SECONDS)
    ax1.plot(sizes, ms_times, marker='o', linewidth=2.2, color='#4b9296', label='Merge Sort', markersize=6)
    ax1.plot(sizes, qs_times, marker='s', linewidth=2.2, color='#a80824', label='Quick Sort', markersize=6)
    
    ax1.set_title(f"TIME COMPLEXITY PERFORMANCE ({selected_data_type.upper()})", color='#83b389', fontfamily='monospace', fontsize=11, fontweight='bold', pad=12)
    ax1.set_xlabel("Input Size (N)", color='#83b389', fontfamily='monospace', fontsize=9)
    ax1.set_ylabel("Time in Seconds (s)", color='#83b389', fontfamily='monospace', fontsize=9)
    ax1.tick_params(colors='#d4e6e5', labelsize=8)
    ax1.grid(True, linestyle='--', alpha=0.25, color='#215c6d')
    ax1.legend(facecolor='#14221c', edgecolor='#4b9296', labelcolor='#d4e6e5')

    for i, txt in enumerate(ms_times):
        ax1.annotate(f"{txt:.3f}s", (sizes[i], ms_times[i]), textcoords="offset points", xytext=(0,6), ha='center', color='#4b9296', fontsize=7.5, fontfamily='monospace')
    for i, txt in enumerate(qs_times):
        ax1.annotate(f"{txt:.3f}s", (sizes[i], qs_times[i]), textcoords="offset points", xytext=(0,-12), ha='center', color='#ff7b93', fontsize=7.5, fontfamily='monospace')

    # CHART 2: PEAK MEMORY USAGE (KiB)
    ax2.plot(sizes, ms_mems, marker='o', linewidth=2.2, color='#83b389', label='Merge Sort', markersize=6)
    ax2.plot(sizes, qs_mems, marker='s', linewidth=2.2, color='#ff7b93', label='Quick Sort', markersize=6)
    
    ax2.set_title(f"SPACE COMPLEXITY / PEAK MEMORY ({selected_data_type.upper()})", color='#83b389', fontfamily='monospace', fontsize=11, fontweight='bold', pad=12)
    ax2.set_xlabel("Input Size (N)", color='#83b389', fontfamily='monospace', fontsize=9)
    ax2.set_ylabel("Peak Memory (KiB)", color='#83b389', fontfamily='monospace', fontsize=9)
    ax2.tick_params(colors='#d4e6e5', labelsize=8)
    ax2.grid(True, linestyle='--', alpha=0.25, color='#215c6d')
    ax2.legend(facecolor='#14221c', edgecolor='#83b389', labelcolor='#d4e6e5')

    for i, txt in enumerate(ms_mems):
        ax2.annotate(f"{txt:.1f}K", (sizes[i], ms_mems[i]), textcoords="offset points", xytext=(0,6), ha='center', color='#83b389', fontsize=7.5, fontfamily='monospace')
    for i, txt in enumerate(qs_mems):
        ax2.annotate(f"{txt:.1f}K", (sizes[i], qs_mems[i]), textcoords="offset points", xytext=(0,-12), ha='center', color='#ff7b93', fontsize=7.5, fontfamily='monospace')

    plt.tight_layout()
    return fig
