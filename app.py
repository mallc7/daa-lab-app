import streamlit as st
import matplotlib.pyplot as plt
import base64
import os

# Import local modules
import style_utils
import algorithms

# Page Configuration
st.set_page_config(
    page_title="CMP-307 Design and Analysis of Algorithms Laboratory",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject Cyberpunk CSS & custom fonts
style_utils.inject_cyberpunk_css()

# Base64 logo loader
def get_logo_base64():
    logo_path = os.path.join(os.path.dirname(__file__), "gce_logo.jpeg")
    if os.path.exists(logo_path):
        with open(logo_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None

logo_b64 = get_logo_base64()
logo_html = ""
if logo_b64:
    logo_html = f'''<img src="data:image/jpeg;base64,{logo_b64}" style="height:70px; width:70px; object-fit:contain; background:#ffffff; border-radius:4px; padding:4px; margin-right:18px; vertical-align:middle; border:1px solid #4b9296; box-shadow:0 0 10px rgba(131,179,137,0.5);"/>'''

# Header
st.markdown(f'''
<div class="cyber-header" style="display:flex; align-items:center; justify-content:center; flex-direction:column; padding:16px 20px;">
    <div style="display:flex; align-items:center; justify-content:center;">
        {logo_html}
        <div style="text-align:left;">
            <div class="title-ironspace">GOA COLLEGE OF ENGINEERING</div>
            <div class="subtitle-normalmode">CMP-307 &ndash; Design and Analysis of Algorithms Laboratory</div>
            <div style="font-family:'Share Tech Mono',monospace; font-size:13px; color:#83b389; margin-top:3px; letter-spacing:1.5px; text-transform:uppercase;">Academic Year 2026&ndash;2027</div>
        </div>
    </div>
</div>
''', unsafe_allow_html=True)

# Session state initialization for navbar
if "selected_experiment" not in st.session_state:
    st.session_state.selected_experiment = "Experiment 1: Implement MinMax Algorithm"

def set_experiment(exp_name):
    st.session_state.selected_experiment = exp_name

# --- TOP HORIZONTAL NAVIGATION BAR ---
nav_col1, nav_col2 = st.columns(2)

with nav_col1:
    st.button(
        "EXPERIMENT 1: MIN-MAX ALGORITHM",
        key="nav_exp1",
        use_container_width=True,
        on_click=set_experiment,
        args=("Experiment 1: Implement MinMax Algorithm",)
    )

with nav_col2:
    st.button(
        "EXPERIMENT 2: MERGE SORT & QUICK SORT",
        key="nav_exp2",
        use_container_width=True,
        on_click=set_experiment,
        args=("Experiment 2: Implement Merge Sort and Quick Sort",)
    )

st.markdown("<br/>", unsafe_allow_html=True)

# Sidebar Sync & Info
st.sidebar.markdown('''
<div style="font-family:'Orbitron',sans-serif; font-size:16px; color:#83b389; font-weight:bold; letter-spacing:1px; margin-bottom:10px;">
DAA EXPERIMENTS
</div>
''', unsafe_allow_html=True)

exp_options = [
    "Experiment 1: Implement MinMax Algorithm",
    "Experiment 2: Implement Merge Sort and Quick Sort"
]

curr_idx = exp_options.index(st.session_state.selected_experiment) if st.session_state.selected_experiment in exp_options else 0

selected_experiment = st.sidebar.selectbox(
    "Select Lab Experiment",
    exp_options,
    index=curr_idx
)

# Update state from sidebar
st.session_state.selected_experiment = selected_experiment

if selected_experiment.startswith("Experiment 1"):
    st.sidebar.markdown('''
    <div class="cyber-card" style="margin-top:20px; font-size:13px;">
        <div style="font-family:'Orbitron',sans-serif; color:#4b9296; font-size:14px; font-weight:bold; margin-bottom:8px;">
            ALGORITHM INFO
        </div>
        <div style="color:#d4e6e5; line-height:1.4;">
            <b>Divide & Conquer MinMax:</b><br/>
            Splits array into left and right halves recursively until 1 or 2 elements remain.<br/><br/>
            <b>Comparisons:</b><br/>
            \( T(n) = 2T(n/2) + 2 \)<br/>
            Total comparisons: \(\\frac{3n}{2} - 2\)<br/>
            vs Naive: \(2(n-1)\)
        </div>
    </div>
    ''', unsafe_allow_html=True)
else:
    st.sidebar.markdown('''
    <div class="cyber-card" style="margin-top:20px; font-size:13px;">
        <div style="font-family:'Orbitron',sans-serif; color:#4b9296; font-size:14px; font-weight:bold; margin-bottom:8px;">
            ALGORITHM INFO
        </div>
        <div style="color:#d4e6e5; line-height:1.4;">
            <b>Merge Sort:</b><br/>
            Divide & Conquer | Stable<br/>
            Time: \(O(n \log n)\)<br/>
            Space: \(O(n)\)<br/><br/>
            <b>Quick Sort:</b><br/>
            Partitioning | In-place<br/>
            Time: Avg \(O(n \log n)\), Worst \(O(n^2)\)<br/>
            Space: \(O(\log n)\)
        </div>
    </div>
    ''', unsafe_allow_html=True)


# --- SOURCE CODES ---
EXP1B_SOURCE_CODE = '''import matplotlib.pyplot as plt
import networkx as nx

steps = []

def maxmin(i, j, G, parent=None, edge_label=""):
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
        max1, min1 = maxmin(i, mid, G, node_id, "L")
        max2, min2 = maxmin(mid + 1, j, G, node_id, "R")
        mx = max(max1, max2)
        mn = min(min1, min2)

    node_label = f"i={i}, j={j}\\n{arr[i:j+1]}\\nMin:{mn}, Max:{mx}"
    G.add_node(node_id, label=node_label)

    if parent:
        G.add_edge(parent, node_id, label=edge_label)

    step_num = len(steps) + 1
    steps.append(
        {
            "step": step_num, "i": i, "j": j, "min": mn, "max": mx,
        }
    )

    return mx, mn
'''

MERGESORT_SOURCE_CODE = '''# Code: MergeSort
a = []
b = []

def print_partitioned_array(low, mid, high):
    formatted_output = []
    for idx, val in enumerate(a):
        formatted_output.append(str(val))
        if (idx == mid or idx == high) and idx != len(a) - 1:
            formatted_output.append("|")
    print(" ".join(formatted_output))

def merge(low, mid, high):
    global a, b
    h = low
    j = mid + 1
    i = low
    while h <= mid and j <= high:
        if a[h] <= a[j]:
            b[i] = a[h]
            h = h + 1
        else:
            b[i] = a[j]
            j = j + 1
        i = i + 1
    if h > mid:
        for k in range(j, high + 1):
            b[i] = a[k]
            i = i + 1
    else:
        for k in range(h, mid + 1):
            b[i] = a[k]
            i = i + 1
    for k in range(low, high + 1):
        a[k] = b[k]
    print_partitioned_array(low, mid, high)

def merge_sort(low, high):
    if low < high:
        mid = (low + high) // 2
        print_partitioned_array(low, mid, high)
        merge_sort(low, mid)
        merge_sort(mid + 1, high)
        merge(low, mid, high)

user_input = input("Enter elements separated by spaces: ")
a = user_input.split()
b = [None] * len(a)
print("\\nTrace of All Array States:")
merge_sort(0, len(a) - 1)
print("\\nFinal Sorted Array:")
print(" ".join(a))
'''

QUICKSORT_SOURCE_CODE = '''# Code: QuickSort
import os
import random
import string
import sys
import time
import tracemalloc

def quick_sort(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)
        print_list(arr, pivot_index, low, high)
        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, low, pivot_index + 1)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] > pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def print_list(arr, pivot_idx=-1, low=-1, high=-1):
    items = []
    for idx, val in enumerate(arr):
        if pivot_idx != -1 and idx == low and pivot_idx == low:
            items.append("[]")
        if idx == pivot_idx:
            items.append(f"\\033[1;7m{val}\\033[0m")
        else:
            items.append(str(val))
        if pivot_idx != -1 and idx == high and pivot_idx == high:
            items.append("[]")
    print("[" + ", ".join(items) + "]")

user_input = input("Enter elements separated by spaces: ")
elements = user_input.split()
print("\\nQuick Sort Steps:")
print_list(elements)
quick_sort(elements, 0, len(elements) - 1)
print("\\nSorted list in descending order:")
print_list(elements)
'''


# --- MAIN CONTENT ---
if selected_experiment == "Experiment 1: Implement MinMax Algorithm":
    exp_aim = "Implementation of MinMax algorithm"
    
    st.markdown('''
    <div class="cyber-card">
        <div style="font-family:'Orbitron',sans-serif; font-size:20px; color:#83b389; font-weight:bold; letter-spacing:1px;">
            EXPERIMENT 1: Implement MinMax Algorithm
        </div>
        <div style="font-family:'Share Tech Mono',monospace; font-size:14px; color:#4b9296; margin-top:4px;">
            <b>Aim:</b> Implementation of MinMax algorithm
        </div>
    </div>
    ''', unsafe_allow_html=True)

    # Input Section
    st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:14px; margin-bottom:6px;'>INPUT CONFIGURATION</div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        preset = st.selectbox(
            "Quick Preset Arrays",
            [
                "Custom Input",
                "[22, 13, -5, 8, 90, 41, 0, 77]",
                "[100, 45, 12, 89, 234, 1, 99]",
                "[9, 8, 7, 6, 5, 4, 3, 2, 1]",
                "[-10, -50, -2, -80, -1]"
            ]
        )

    with col2:
        if preset == "Custom Input":
            default_val = "22 13 -5 8 90 41 0 77"
        else:
            default_val = preset.replace("[", "").replace("]", "").replace(",", " ")
            
        user_input = st.text_input(
            "Enter numbers (separated by space or comma):",
            value=default_val
        )

    # Parse Input
    try:
        raw_list = user_input.replace(",", " ").split()
        arr = [int(x) for x in raw_list]
    except ValueError:
        st.error("Invalid input! Please enter space or comma-separated integers.")
        arr = []

    if arr:
        if len(arr) > 16:
            st.warning("Note: Array length > 16 may cause dense recursion tree visualization.")

        G, root_id, steps, maximum, minimum = algorithms.run_minmax(arr)
        st.markdown("<br/>", unsafe_allow_html=True)

        c_res1, c_res2, c_res3 = st.columns([1, 1, 1])
        with c_res1:
            st.markdown(f'''
            <div class="result-badge" style="width:100%;">
                <div class="result-title">TOTAL ELEMENTS (N)</div>
                <div class="result-val">{len(arr)}</div>
            </div>
            ''', unsafe_allow_html=True)

        with c_res2:
            st.markdown(f'''
            <div class="result-badge" style="width:100%; border-color:#9c0d28;">
                <div class="result-title" style="color:#ff7b93;">MINIMUM VALUE</div>
                <div class="result-val" style="color:#ff7b93;">{minimum}</div>
            </div>
            ''', unsafe_allow_html=True)

        with c_res3:
            st.markdown(f'''
            <div class="result-badge" style="width:100%; border-color:#83b389;">
                <div class="result-title" style="color:#83b389;">MAXIMUM VALUE</div>
                <div class="result-val" style="color:#83b389;">{maximum}</div>
            </div>
            ''', unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["RECURSION TREE VISUALIZATION", "PROGRAM SOURCE CODE"])

        with tab1:
            st.markdown("<br/>", unsafe_allow_html=True)
            fig = algorithms.render_cyberpunk_tree(G, root_id, minimum, maximum)
            st.pyplot(fig, use_container_width=True)

        with tab2:
            st.markdown("<br/>", unsafe_allow_html=True)
            st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:14px; margin-bottom:8px;'>EXPERIMENT 1B SOURCE CODE (exp1B.py)</div>", unsafe_allow_html=True)
            st.code(EXP1B_SOURCE_CODE, language="python")


elif selected_experiment == "Experiment 2: Implement Merge Sort and Quick Sort":
    exp_aim = "Implement Merge Sort and Quick Sort; measure performance on varying input sizes."

    st.markdown('''
    <div class="cyber-card">
        <div style="font-family:'Orbitron',sans-serif; font-size:20px; color:#83b389; font-weight:bold; letter-spacing:1px;">
            EXPERIMENT 2: Implement Merge Sort and Quick Sort
        </div>
        <div style="font-family:'Share Tech Mono',monospace; font-size:14px; color:#4b9296; margin-top:4px;">
            <b>Aim:</b> Implement Merge Sort and Quick Sort; measure performance on varying input sizes.
        </div>
    </div>
    ''', unsafe_allow_html=True)

    tab_trace, tab_tree, tab_bench, tab_ms_code, tab_qs_code = st.tabs([
        "SORTING INTERACTIVE TRACES",
        "RECURSION TREE VISUALIZATIONS",
        "PERFORMANCE BENCHMARK DASHBOARD",
        "MERGE SORT SOURCE CODE",
        "QUICK SORT SOURCE CODE"
    ])

    with tab_trace:
        st.markdown("<br/>", unsafe_allow_html=True)
        col_algo, col_input = st.columns([1, 2])

        with col_algo:
            chosen_sort = st.radio("Select Sorting Algorithm", ["Merge Sort", "Quick Sort"], key="radio_trace")

        with col_input:
            if chosen_sort == "Merge Sort":
                default_trace_input = "L F S R G C J M"
            else:
                default_trace_input = "-2 87 -1 -44 -40 -47 1 -64 95 77"

            trace_user_input = st.text_input(
                "Enter elements separated by spaces:",
                value=default_trace_input,
                key="trace_input_key"
            )

        elements_list = trace_user_input.split()

        if elements_list:
            if chosen_sort == "Merge Sort":
                st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:14px; margin-top:15px;'>MERGE SORT STEP-BY-STEP PARTITION TRACE</div>", unsafe_allow_html=True)
                sorted_arr, trace_lines = algorithms.run_mergesort_trace(elements_list)

                st.markdown(f"<div style='font-family:Share Tech Mono; color:#4b9296; font-size:14px;'>Trace of All Array States:</div>", unsafe_allow_html=True)
                
                trace_box_content = "\n".join(trace_lines)
                st.code(trace_box_content, language="text")

                st.markdown(f"""
                <div class="result-badge">
                    <div class="result-title">FINAL SORTED ARRAY</div>
                    <div class="result-val">{' '.join(sorted_arr)}</div>
                </div>
                """, unsafe_allow_html=True)

            else:
                st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:14px; margin-top:15px;'>QUICK SORT STEP-BY-STEP PARTITION TRACE</div>", unsafe_allow_html=True)
                sorted_arr, trace_steps = algorithms.run_quicksort_trace(elements_list)

                st.markdown(f"<div style='font-family:Share Tech Mono; color:#4b9296; font-size:14px;'>Quick Sort Partition Steps:</div>", unsafe_allow_html=True)

                qs_box_lines = []
                for step_info in trace_steps:
                    qs_box_lines.append(step_info["array_snapshot"])

                st.code("\n".join(qs_box_lines), language="text")

                st.markdown(f"""
                <div class="result-badge" style="border-color:#a80824;">
                    <div class="result-title" style="color:#ff7b93;">FINAL SORTED ARRAY (DESCENDING ORDER)</div>
                    <div class="result-val" style="color:#ff7b93;">[{', '.join(sorted_arr)}]</div>
                </div>
                """, unsafe_allow_html=True)

    with tab_tree:
        st.markdown("<br/>", unsafe_allow_html=True)
        col_t_algo, col_t_input = st.columns([1, 2])

        with col_t_algo:
            chosen_tree_sort = st.radio("Select Tree Algorithm", ["Merge Sort Tree", "Quick Sort Tree"], key="radio_tree")

        with col_t_input:
            if chosen_tree_sort == "Merge Sort Tree":
                default_tree_input = "L F S R G C J M"
            else:
                default_tree_input = "-2 87 -1 -44 -40 -47 1 -64 95 77"

            tree_user_input = st.text_input(
                "Enter elements for tree visualization:",
                value=default_tree_input,
                key="tree_input_key"
            )

        tree_elements = tree_user_input.split()

        if tree_elements:
            if len(tree_elements) > 12:
                st.warning("Note: Input size > 12 may create a dense tree plot.")

            if chosen_tree_sort == "Merge Sort Tree":
                G_ms, root_ms, final_ms = algorithms.run_mergesort_tree(tree_elements)
                tree_title = f"MERGE SORT RECURSION TREE\nFINAL SORTED -> {' '.join(final_ms)}"
                fig_tree = algorithms.render_cyberpunk_sort_tree(G_ms, root_ms, tree_title)
            else:
                G_qs, root_qs, final_qs = algorithms.run_quicksort_tree(tree_elements)
                tree_title = f"QUICK SORT RECURSION TREE\nFINAL SORTED (DESCENDING) -> [{', '.join(final_qs)}]"
                fig_tree = algorithms.render_cyberpunk_sort_tree(G_qs, root_qs, tree_title)

            st.pyplot(fig_tree, use_container_width=True)

    with tab_bench:
        st.markdown("<br/>", unsafe_allow_html=True)
        st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:16px; margin-bottom:10px;'>HIGH-TECH PERFORMANCE BENCHMARKING (TIME & SPACE)</div>", unsafe_allow_html=True)

        col_b1, col_b2 = st.columns([1, 2])
        with col_b1:
            selected_type = st.selectbox(
                "Select Data Type for Benchmarking Graph",
                ["Integers", "Floats", "Alphabets", "Strings"],
                index=0
            )

        with col_b2:
            st.write("")
            run_live = st.button("RUN LIVE BENCHMARK (TEST ALL INPUT SIZES)")

        if "benchmark_data" not in st.session_state or run_live:
            with st.spinner("Executing time (s) & peak memory (KiB) benchmarks across N = [1000, 2500, 5000, 7500, 10000]..."):
                st.session_state["benchmark_data"] = algorithms.run_benchmarks(
                    sizes=[1000, 2500, 5000, 7500, 10000],
                    types=["Integers", "Floats", "Alphabets", "Strings"]
                )

        results = st.session_state["benchmark_data"]

        chart_fig = algorithms.render_benchmark_charts(results, selected_type)
        st.pyplot(chart_fig, use_container_width=True)

        st.markdown("<div style='font-family:Orbitron; color:#4b9296; font-size:14px; margin-top:20px; margin-bottom:8px;'>BENCHMARK DATA SUMMARY TABLES</div>", unsafe_allow_html=True)
        
        sizes = [1000, 2500, 5000, 7500, 10000]

        time_rows = ""
        for t in ["Integers", "Floats", "Alphabets", "Strings"]:
            row_cells = "".join([f"<td>{results['Merge Sort']['time'][t][n]:.6f}s / {results['Quick Sort']['time'][t][n]:.6f}s</td>" for n in sizes])
            time_rows += f"<tr><td><b>{t}</b></td>{row_cells}</tr>"

        st.markdown(f"""
        <div style='font-family:Share Tech Mono; color:#83b389; font-size:13px; margin-top:10px;'><b>EXECUTION TIME (Merge Sort / Quick Sort in seconds):</b></div>
        <table class="cyber-table">
            <thead>
                <tr>
                    <th>DATA TYPE</th>
                    <th>N = 1000</th>
                    <th>N = 2500</th>
                    <th>N = 5000</th>
                    <th>N = 7500</th>
                    <th>N = 10000</th>
                </tr>
            </thead>
            <tbody>
                {time_rows}
            </tbody>
        </table>
        """, unsafe_allow_html=True)

        mem_rows = ""
        for t in ["Integers", "Floats", "Alphabets", "Strings"]:
            row_cells = "".join([f"<td>{results['Merge Sort']['memory'][t][n]:.2f} / {results['Quick Sort']['memory'][t][n]:.2f}</td>" for n in sizes])
            mem_rows += f"<tr><td><b>{t}</b></td>{row_cells}</tr>"

        st.markdown(f"""
        <div style='font-family:Share Tech Mono; color:#ff7b93; font-size:13px; margin-top:15px;'><b>PEAK MEMORY USAGE (Merge Sort / Quick Sort in KiB):</b></div>
        <table class="cyber-table">
            <thead>
                <tr>
                    <th>DATA TYPE</th>
                    <th>N = 1000</th>
                    <th>N = 2500</th>
                    <th>N = 5000</th>
                    <th>N = 7500</th>
                    <th>N = 10000</th>
                </tr>
            </thead>
            <tbody>
                {mem_rows}
            </tbody>
        </table>
        """, unsafe_allow_html=True)

    with tab_ms_code:
        st.markdown("<br/>", unsafe_allow_html=True)
        st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:14px; margin-bottom:8px;'>MERGE SORT SOURCE CODE (MergeSort.py)</div>", unsafe_allow_html=True)
        st.code(MERGESORT_SOURCE_CODE, language="python")

    with tab_qs_code:
        st.markdown("<br/>", unsafe_allow_html=True)
        st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:14px; margin-bottom:8px;'>QUICK SORT SOURCE CODE (QuickSort.py)</div>", unsafe_allow_html=True)
        st.code(QUICKSORT_SOURCE_CODE, language="python")


# Footer
st.markdown(f'''
<div class="cyber-footer">
    <div class="footer-left">
        <span class="footer-badge">SEM V</span>
        <span>GOA COLLEGE OF ENGINEERING</span> | 
        <span>CMP-307 DAA LAB</span> | 
        <span>AY 2026&ndash;2027</span> | 
        <span style="color:#ff7b93; font-weight:bold;">ROLL NO: 24B-CO-032</span>
    </div>
    <div class="footer-right">
        Aim: {exp_aim}
    </div>
</div>
''', unsafe_allow_html=True)
