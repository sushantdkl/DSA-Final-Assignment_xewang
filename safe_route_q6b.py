# >>>  Q6-B  |  RescueRoute : Safest Path Finder  <<<
# >>>----------------------------------------------<<<
#
#   OBJECTIVE ->
#       Given a weighted graph where edge weights represent
#       safety probabilities (0-1), find the safest path
#       from a chosen source to every other node.
#
#   TECHNIQUE ->
#       Dijkstra + log-probability transform:
#         1. Transform probability p  ->  -log(p)
#         2. Run Dijkstra on the transformed graph
#         3. Convert back: safety = exp(-distance)
#
#   RATIONALE ->
#       max(P1 * P2 * ...) == min(-log P1 - log P2 - ...)
#       which is a standard shortest-path problem.
#
#   COMPLEXITY ->
#       Runtime  :  O((V + E) log V)
#       Memory   :  O(V + E)
#
#   GRAPH NODES ->  KTM, JA, JB, PH, BS  (Nepali rescue)
#
#   VISUAL THEME -> Petrified Wood / Champagne  (EARTHY)
#
# >>>----------------------------------------------<<<

import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import math


# -> graph data : rescue network

rescue_graph: dict[str, list[tuple[str, float]]] = {
    "KTM": [("JA", 0.9), ("JB", 0.8)],
    "JA":  [("KTM", 0.9), ("PH", 0.95), ("BS", 0.7)],
    "JB":  [("KTM", 0.8), ("JA", 0.6), ("BS", 0.9)],
    "PH":  [("JA", 0.95), ("BS", 0.85)],
    "BS":  [("JA", 0.7), ("JB", 0.9), ("PH", 0.85)],
}


# -> algorithm : safest_path (dijkstra)

def safest_path(
    adj_list: dict[str, list[tuple[str, float]]],
    origin: str,
) -> tuple[dict[str, float], dict[str, str]]:
    """
    Compute safest paths from *origin* to all reachable nodes.

    Parameters
    ----------
    adj_list : dict
        Adjacency list with (neighbour, probability).
    origin : str
        Starting node.

    Returns
    -------
    tuple
        (safety_map, predecessor)
    """

    log_dist: dict[str, float] = {
        node: float("inf") for node in adj_list}
    log_dist[origin] = 0.0

    predecessor: dict[str, str] = {}
    priority_queue: list[tuple[float, str]] = [(0.0, origin)]

    while priority_queue:
        current_dist, current_node = heapq.heappop(
            priority_queue)

        for neighbour, prob in adj_list[current_node]:
            edge_weight = -math.log(prob)

            tentative = current_dist + edge_weight
            if tentative < log_dist[neighbour]:
                log_dist[neighbour]      = tentative
                predecessor[neighbour]   = current_node
                heapq.heappush(
                    priority_queue, (tentative, neighbour))

    safety_map = {
        node: math.exp(-log_dist[node])
        for node in log_dist}
    return safety_map, predecessor


# -> gui callbacks

def show_safest_path():
    """Run Dijkstra from the selected source."""
    origin = source_var.get()
    safety_map, predecessor = safest_path(
        rescue_graph, origin)

    output_text.config(state=tk.NORMAL)
    output_text.delete(1.0, tk.END)

    output_text.insert(
        tk.END,
        f"  SAFEST PATHS FROM: {origin}\n", "header_tag")
    output_text.insert(tk.END, "\u2500" * 50 + "\n\n")

    for node in sorted(rescue_graph.keys()):
        route: list[str] = []
        cursor = node
        while cursor != origin:
            route.append(cursor)
            cursor = predecessor.get(cursor, origin)
            if cursor == origin:
                route.append(origin)
                break
        route.reverse()

        path_str = " \u2192 ".join(route)
        output_text.insert(
            tk.END, f" To {node}:\n", "node_tag")
        output_text.insert(
            tk.END, f"   Path:   {path_str}\n")
        output_text.insert(
            tk.END,
            f"   Safety: {safety_map[node] * 100:.2f}%\n\n",
            "prob_tag")

    output_text.config(state=tk.DISABLED)


def reset_output():
    """Clear the output area."""
    output_text.config(state=tk.NORMAL)
    output_text.delete(1.0, tk.END)
    output_text.config(state=tk.DISABLED)


# >>>  TKINTER  ->  Petrified Wood / Champagne  <<<

WOOD_BG        = "#5A4D41"
WOOD_CARD      = "#6B5D50"
CHAMPAGNE      = "#E3D1B4"
CHAMPAGNE_LT   = "#F0E6D4"
SAGE_ACCENT    = "#70827D"
SAGE_LT        = "#8FA69F"
TEXT_DARK      = "#2A2420"
OCHRE_TAG      = "#A45D3D"

root = tk.Tk()
root.title("RescueRoute  \u2502  Safest Path Finder")
root.geometry("780x660")
root.configure(bg=CHAMPAGNE_LT)

# -> style configuration
style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox",
                fieldbackground="white",
                background=SAGE_ACCENT,
                foreground=TEXT_DARK,
                arrowcolor=WOOD_BG)
root.option_add("*TCombobox*Listbox.background", "white")
root.option_add("*TCombobox*Listbox.foreground", TEXT_DARK)
root.option_add("*TCombobox*Listbox.selectBackground",
                SAGE_ACCENT)
root.option_add("*TCombobox*Listbox.selectForeground",
                "white")

# -> main frame
main_frame = tk.Frame(root, bg=CHAMPAGNE_LT, padx=30, pady=20)
main_frame.pack(fill=tk.BOTH, expand=True)

# -> wood accent bar
tk.Frame(main_frame, bg=WOOD_BG, height=4).pack(fill="x")

# -> title
tk.Label(
    main_frame, text="\u2694  RESCUE ROUTE",
    font=("Book Antiqua", 24, "bold"),
    bg=CHAMPAGNE_LT, fg=WOOD_BG
).pack(pady=(14, 0))

tk.Label(
    main_frame,
    text="Safest Path Analysis  (Dijkstra Algorithm)",
    font=("Book Antiqua", 10),
    bg=CHAMPAGNE_LT, fg=SAGE_ACCENT
).pack(pady=(0, 10))

# -> control panel
ctrl_border = tk.Frame(main_frame,
                       bg=WOOD_BG, padx=2, pady=2)
ctrl_border.pack(fill=tk.X, pady=8)

ctrl = tk.Frame(ctrl_border,
                bg=CHAMPAGNE, padx=16, pady=14)
ctrl.pack(fill="both")

tk.Label(
    ctrl, text="STARTING BASE:",
    font=("Book Antiqua", 10, "bold"),
    bg=CHAMPAGNE, fg=TEXT_DARK
).grid(row=0, column=0, padx=10)

source_var = tk.StringVar(value="KTM")
source_dropdown = ttk.Combobox(
    ctrl, textvariable=source_var,
    values=list(rescue_graph.keys()),
    state="readonly", width=14
)
source_dropdown.grid(row=0, column=1, padx=10)

tk.Button(
    ctrl, text="FIND PATHS",
    command=show_safest_path,
    bg=SAGE_ACCENT, fg="white",
    font=("Book Antiqua", 10, "bold"),
    relief="flat", padx=16, pady=4, cursor="hand2"
).grid(row=0, column=2, padx=10)

tk.Button(
    ctrl, text="CLEAR", command=reset_output,
    bg=WOOD_BG, fg=CHAMPAGNE,
    font=("Book Antiqua", 10),
    relief="flat", padx=12, pady=4, cursor="hand2"
).grid(row=0, column=3, padx=10)

# -> output area
txt_frame = tk.Frame(main_frame, bg=CHAMPAGNE_LT)
txt_frame.pack(fill=tk.BOTH, expand=True, pady=14)

output_text = tk.Text(
    txt_frame, wrap=tk.WORD, state=tk.DISABLED,
    bg=CHAMPAGNE, fg=TEXT_DARK,
    font=("Consolas", 11),
    padx=16, pady=16, borderwidth=0,
    highlightthickness=2,
    highlightbackground=WOOD_BG
)
output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

output_text.tag_configure(
    "header_tag", foreground=WOOD_BG,
    font=("Book Antiqua", 13, "bold"))
output_text.tag_configure(
    "node_tag", foreground=OCHRE_TAG,
    font=("Book Antiqua", 11, "bold"))
output_text.tag_configure(
    "prob_tag", foreground=SAGE_ACCENT,
    font=("Consolas", 10, "italic"))

scrollbar = ttk.Scrollbar(txt_frame,
                           command=output_text.yview)
output_text.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# -> bottom bar
tk.Frame(main_frame, bg=WOOD_BG, height=3).pack(
    fill="x", side="bottom")

root.mainloop()
