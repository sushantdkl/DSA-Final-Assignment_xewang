# ###########################################################
# ##                                                       ##
# ##   Q6-C  @@  RescueRoute : Throughput Optimizer        ##
# ##                                                       ##
# ###########################################################
#
#   @@ Objective
#      Determine the maximum number of rescue trucks
#      routable per hour from a source base to a dest
#      base, respecting road-segment capacities.
#
#   @@ Technique
#      Edmonds-Karp (BFS-based Ford-Fulkerson):
#        1. Build residual graph from capacity matrix
#        2. Repeat:
#             a. BFS for shortest augmenting path
#             b. Compute bottleneck
#             c. Update residual capacities
#        3. When no augmenting path exists, return flow
#
#   @@ Complexity
#      Runtime  :  O(V * E^2)
#      Memory   :  O(V^2)
#
#   @@ Graph Nodes   KTM, JA, JB, PH, BS
#
#   @@ Visual Theme  Estate Navy / Burnt Ochre  (EXECUTIVE)
#
# ###########################################################

import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque


# @@ graph data : capacity network (trucks / hour)

capacity_graph: dict[str, dict[str, int]] = {
    "KTM": {"JA": 10, "JB": 15},
    "JA":  {"KTM": 0, "PH": 8, "BS": 5},
    "JB":  {"KTM": 0, "JA": 4, "BS": 12},
    "PH":  {"JA": 8, "BS": 6},
    "BS":  {"JA": 5, "JB": 12, "PH": 6},
}


# @@ helper : BFS augmenting-path search

def bfs_augmenting(
    residual: dict[str, dict[str, int]],
    source: str,
    sink: str,
    predecessor: dict[str, str],
) -> bool:
    """
    BFS for an augmenting path in the residual graph.

    Parameters
    ----------
    residual    : dict   Residual capacity graph.
    source      : str    Start node.
    sink        : str    Target node.
    predecessor : dict   Filled with parent pointers.

    Returns
    -------
    bool   True when an augmenting path exists.
    """
    visited: set[str] = set()
    queue: deque[str] = deque([source])
    visited.add(source)

    while queue:
        current = queue.popleft()
        for neighbour in residual.get(current, {}):
            if (neighbour not in visited
                    and residual[current][neighbour] > 0):
                visited.add(neighbour)
                predecessor[neighbour] = current
                if neighbour == sink:
                    return True
                queue.append(neighbour)

    return False


# @@ algorithm : Edmonds-Karp max-flow

def edmonds_karp(
    cap: dict[str, dict[str, int]],
    source: str,
    sink: str,
) -> int:
    """
    Maximum flow from *source* to *sink* via Edmonds-Karp.

    Parameters
    ----------
    cap    : dict   Original capacity graph.
    source : str    Source node identifier.
    sink   : str    Sink node identifier.

    Returns
    -------
    int   Maximum flow value (trucks per hour).
    """

    residual: dict[str, dict[str, int]] = {
        node: dict(edges) for node, edges in cap.items()
    }

    total_flow: int = 0

    while True:
        predecessor: dict[str, str] = {}
        if not bfs_augmenting(
                residual, source, sink, predecessor):
            break

        bottleneck = float("inf")
        node = sink
        while node != source:
            bottleneck = min(
                bottleneck, residual[predecessor[node]][node])
            node = predecessor[node]

        node = sink
        while node != source:
            parent = predecessor[node]
            residual[parent][node] -= bottleneck
            residual[node][parent] = (
                residual.get(node, {}).get(parent, 0)
                + bottleneck)
            node = parent

        total_flow += bottleneck

    return total_flow


# @@ gui callback

def calculate_max_flow():
    """Validate inputs, run Edmonds-Karp, display result."""
    src = source_var.get()
    dst = sink_var.get()

    if src not in capacity_graph or dst not in capacity_graph:
        messagebox.showerror("Selection Error",
                             "Please select valid locations.")
        return
    if src == dst:
        messagebox.showwarning("Logic Error",
                               "Source and Destination "
                               "cannot be the same.")
        return

    flow_result = edmonds_karp(capacity_graph, src, dst)

    res_title_lbl.config(
        text=f"OPTIMIZED THROUGHPUT:  {src} \u2192 {dst}")
    res_value_lbl.config(
        text=f"{flow_result}  Trucks / Hour")


# ###########################################################
#   TKINTER  @@  Estate Navy / Burnt Ochre  (EXECUTIVE)
# ###########################################################

NAVY_BG        = "#2C3E50"
NAVY_CARD      = "#34495E"
OCHRE          = "#A45D3D"
OCHRE_LT       = "#C47050"
SILK_TEXT       = "#D8D0C5"
SILK_DIM        = "#A9B7C0"
CHAMPAGNE      = "#E3D1B4"

root = tk.Tk()
root.title("RescueRoute  \u2502  Throughput Optimizer")
root.geometry("700x540")
root.configure(bg=NAVY_BG)

# @@ style
style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox",
                fieldbackground=NAVY_CARD,
                background=OCHRE,
                foreground="white",
                arrowcolor=OCHRE_LT)
root.option_add("*TCombobox*Listbox.background", NAVY_CARD)
root.option_add("*TCombobox*Listbox.foreground", "white")
root.option_add("*TCombobox*Listbox.selectBackground", OCHRE)
root.option_add("*TCombobox*Listbox.selectForeground", "white")

# @@ outer wrapper
shell = tk.Frame(root, bg=NAVY_BG, padx=36, pady=24)
shell.pack(fill=tk.BOTH, expand=True)

# @@ ochre accent stripe
tk.Frame(shell, bg=OCHRE, height=5).pack(fill="x")

# @@ header block
hdr = tk.Frame(shell, bg=NAVY_CARD, padx=24, pady=14)
hdr.pack(fill="x")

tk.Label(
    hdr, text="\U0001f6e1  THROUGHPUT OPTIMIZER",
    font=("Bookman Old Style", 20, "bold"),
    bg=NAVY_CARD, fg=OCHRE_LT
).pack(anchor="w")

tk.Label(
    hdr, text=("Maximum logistics flow between rescue "
               "bases  (Edmonds-Karp)"),
    font=("Bookman Old Style", 9),
    bg=NAVY_CARD, fg=SILK_DIM
).pack(anchor="w")

# @@ control panel
ctrl_wrapper = tk.Frame(shell, bg=OCHRE, padx=2, pady=2)
ctrl_wrapper.pack(fill="x", pady=(16, 0))

ctrl = tk.Frame(ctrl_wrapper,
                bg=NAVY_CARD, padx=20, pady=16)
ctrl.pack(fill="both")
ctrl.columnconfigure(1, weight=1)
ctrl.columnconfigure(3, weight=1)

tk.Label(
    ctrl, text="SOURCE",
    font=("Bookman Old Style", 9, "bold"),
    bg=NAVY_CARD, fg=OCHRE_LT
).grid(row=0, column=0, sticky="w", padx=(0, 8))

source_var = tk.StringVar(value="KTM")
ttk.Combobox(
    ctrl, textvariable=source_var,
    values=list(capacity_graph.keys()),
    state="readonly", width=12
).grid(row=0, column=1, sticky="w")

tk.Label(
    ctrl, text="DESTINATION",
    font=("Bookman Old Style", 9, "bold"),
    bg=NAVY_CARD, fg=OCHRE_LT
).grid(row=0, column=2, sticky="w", padx=(24, 8))

sink_var = tk.StringVar(value="BS")
ttk.Combobox(
    ctrl, textvariable=sink_var,
    values=list(capacity_graph.keys()),
    state="readonly", width=12
).grid(row=0, column=3, sticky="w")

# @@ action button
btn_row = tk.Frame(shell, bg=NAVY_BG)
btn_row.pack(fill="x", pady=16)

tk.Button(
    btn_row, text="\u25b6  COMPUTE MAX FLOW",
    command=calculate_max_flow,
    bg=OCHRE, fg="#FFF8F0",
    font=("Bookman Old Style", 11, "bold"),
    relief="flat", padx=20, pady=8, cursor="hand2",
    activebackground=OCHRE_LT, activeforeground="white"
).pack(side="left", expand=True, fill="x")

# @@ results card
res_outer = tk.Frame(shell, bg=OCHRE, padx=2, pady=2)
res_outer.pack(fill="both", expand=True, pady=(0, 6))

res = tk.Frame(res_outer,
               bg=NAVY_CARD, padx=28, pady=28)
res.pack(fill="both", expand=True)

res_title_lbl = tk.Label(
    res, text="AWAITING INPUT",
    font=("Bookman Old Style", 10, "bold"),
    bg=NAVY_CARD, fg=SILK_DIM
)
res_title_lbl.pack()

res_value_lbl = tk.Label(
    res, text="0  Units",
    font=("Bookman Old Style", 26, "bold"),
    bg=NAVY_CARD, fg=OCHRE_LT
)
res_value_lbl.pack(pady=12)

# @@ bottom stripe
tk.Frame(shell, bg=OCHRE, height=4).pack(
    fill="x", side="bottom")

root.mainloop()
