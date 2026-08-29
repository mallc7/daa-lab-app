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

# Sidebar
st.sidebar.markdown('''
<div style="font-family:'Orbitron',sans-serif; font-size:16px; color:#83b389; font-weight:bold; letter-spacing:1px; margin-bottom:10px;">
DAA EXPERIMENTS
</div>
''', unsafe_allow_html=True)

selected_experiment = st.sidebar.selectbox(
    "Select Lab Experiment",
    ["Experiment 1: Implement MinMax Algorithm"],
    index=0
)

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


# Source Code of Experiment 1B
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

def hierarchy_pos(
    G, root, width=1.0, vert_gap=0.2, vert_loc=0, xcenter=0.5, pos=None
):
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

def draw_final_tree(G, root_id, final_min, final_max):
    pos = hierarchy_pos(G, root_id)
    labels = nx.get_node_attributes(G, "label")

    fig, ax = plt.subplots(figsize=(10, 6))

    plt.title(
        f"Divide & Conquer Min-Max Final Tree\\nFINAL RESULT -> Minimum = {final_min} | Maximum = {final_max}",
        fontsize=12,
        fontweight="bold",
    )

    nx.draw_networkx_edges(G, pos, arrowstyle="-", edge_color="black", width=1.2, ax=ax)

    for node, (x, y) in pos.items():
        ax.text(
            x,
            y,
            labels[node],
            ha="center",
            va="center",
            fontsize=8,
            bbox=dict(boxstyle="square,pad=0.5", fc="white", ec="black", lw=1),
        )

    plt.axis("off")
    plt.tight_layout()
    plt.show()

def main():
    n = int(input("Enter number of elements: "))
    data = input("Enter elements: ").split()

    global arr
    arr = list(map(int, data))

    G = nx.DiGraph()
    root_id = f"[0:{n-1}]"

    maximum, minimum = maxmin(0, n - 1, G)

    print("\\nExecution Steps:")
    for s in steps:
        print(
            f"Step {s['step']}: i={s['i']}, j={s['j']} -> Min: {s['min']}, Max: {s['max']}"
        )

    print(f"\\nFinal Result -> Minimum: {minimum}, Maximum: {maximum}")

    draw_final_tree(G, root_id, minimum, maximum)

if __name__ == "__main__":
    main()
'''


# Main Content Area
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

        # Run Algorithm
        G, root_id, steps, maximum, minimum = algorithms.run_minmax(arr)

        st.markdown("<br/>", unsafe_allow_html=True)

        # Output Results Banner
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

        # Tabs for Visualization and Program Code
        tab1, tab2 = st.tabs(["RECURSION TREE VISUALIZATION", "PROGRAM SOURCE CODE"])

        with tab1:
            st.markdown("<br/>", unsafe_allow_html=True)
            fig = algorithms.render_cyberpunk_tree(G, root_id, minimum, maximum)
            st.pyplot(fig, use_container_width=True)

        with tab2:
            st.markdown("<br/>", unsafe_allow_html=True)
            st.markdown("<div style='font-family:Orbitron; color:#83b389; font-size:14px; margin-bottom:8px;'>EXPERIMENT 1B SOURCE CODE (exp1B.py)</div>", unsafe_allow_html=True)
            st.code(EXP1B_SOURCE_CODE, language="python")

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
