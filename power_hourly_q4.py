# --  Q4 | Task 2 : Hourly Energy Allocation (Greedy)
# --
# --  Objective
# --    Given hourly demand per district and energy sources
# --    with availability windows and costs, allocate energy
# --    each hour using a cost-minimising greedy strategy.
# --
# --  Technique
# --    For each hour, find active sources, sort ascending
# --    by unit cost, fill district demands greedily.
# --
# --  Complexity
# --    Runtime  >>  O(H * S * D)
# --    Memory   >>  O(S + D) per hour
# --
# --  Visual Theme  >>  Velvet Plum / Raw Silk

import tkinter as tk
from tkinter import ttk, messagebox


# -- greedy allocation logic --

def allocate_energy():
    """
    Parse demand + source data, perform hourly greedy
    allocation, display results in the Treeview table.
    """
    for item in tree_alloc.get_children():
        tree_alloc.delete(item)

    try:
        demand_lines = hourly_demand_text.get("1.0", tk.END).strip().splitlines()
        demand_data  = []
        for line in demand_lines:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 4:
                hour, a_demand, b_demand, c_demand = map(int, parts)
                demand_data.append({
                    "hour": hour,
                    "A": a_demand, "B": b_demand, "C": c_demand
                })

        source_lines = sources_text.get("1.0", tk.END).strip().splitlines()
        sources = []
        for line in source_lines:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 5:
                start_hour, end_hour = map(int, parts[3].split("-"))
                sources.append({
                    "id": parts[0], "type": parts[1],
                    "max_capacity": int(parts[2]),
                    "start": start_hour, "end": end_hour,
                    "cost": float(parts[4])
                })

        for demand_entry in demand_data:
            hour = demand_entry["hour"]

            allocation = {"A": 0, "B": 0, "C": 0}
            remaining  = demand_entry.copy()
            remaining.pop("hour")

            available_sources = [
                s for s in sources
                if s["start"] <= hour <= s["end"]
            ]
            available_sources.sort(key=lambda x: x["cost"])

            for source in available_sources:
                capacity_left = source["max_capacity"]
                for district in ["A", "B", "C"]:
                    if remaining[district] > 0 and capacity_left > 0:
                        take = min(remaining[district], capacity_left)
                        allocation[district] += take
                        remaining[district]  -= take
                        capacity_left        -= take

            tree_alloc.insert("", "end", values=(
                f"Hour {hour}",
                allocation["A"], allocation["B"], allocation["C"]
            ))

        status_label.config(text="Hourly Allocation Completed",
                            fg=SILK_TEXT)

    except Exception as e:
        messagebox.showerror("Error", f"Check input format.\n{e}")
        status_label.config(text="Error in Allocation",
                            fg="#A45D3D")


# --  TKINTER  >>  Velvet Plum / Raw Silk  (ROYAL)  --

PLUM_BG       = "#4E354A"
PLUM_CARD     = "#5D4458"
PLUM_DEEP     = "#3D2838"
COGNAC        = "#9B6A4C"
COGNAC_LT     = "#B8845E"
SILK_TEXT      = "#D8D0C5"
SILK_DIM       = "#B0A89D"
CHAMPAGNE     = "#E3D1B4"

root = tk.Tk()
root.title("Task 2  \u2502  Hourly Energy Allocation")
root.geometry("800x720")
root.configure(bg=PLUM_BG)

# -- treeview style --
style = ttk.Style()
style.theme_use("clam")
style.configure("Warm.Treeview",
                background=PLUM_CARD, foreground=SILK_TEXT,
                fieldbackground=PLUM_CARD,
                font=("Constantia", 10), rowheight=24)
style.configure("Warm.Treeview.Heading",
                background=PLUM_DEEP, foreground=CHAMPAGNE,
                font=("Constantia", 10, "bold"))
style.map("Warm.Treeview",
          background=[("selected", COGNAC)])

# -- header bar --
hdr = tk.Frame(root, bg=COGNAC, height=52)
hdr.pack(fill="x")
hdr.pack_propagate(False)

tk.Label(
    hdr, text="\u2618  Hourly Energy Allocation  \u2502  Task 2",
    font=("Constantia", 13, "bold"), bg=COGNAC, fg="#FFF8F0"
).pack(expand=True)

# -- main frame --
main_frame = tk.Frame(root, bg=PLUM_BG, padx=24, pady=14)
main_frame.pack(fill="both", expand=True)

# -- demand input --
tk.Label(
    main_frame, text="\u25b8  HOURLY DEMAND  (Hour, A, B, C)",
    font=("Constantia", 10, "bold"), bg=PLUM_BG, fg=CHAMPAGNE
).pack(anchor="w")

hourly_demand_text = tk.Text(
    main_frame, height=5, font=("Consolas", 11),
    bg=PLUM_CARD, fg=SILK_TEXT, insertbackground="white",
    relief="flat", highlightthickness=1,
    highlightbackground=COGNAC, padx=10, pady=6
)
hourly_demand_text.pack(fill="x", pady=(4, 10))
hourly_demand_text.insert(tk.END,
    "6, 20, 15, 25\n7, 18, 20, 22\n8, 25, 15, 20")

# -- source input --
tk.Label(
    main_frame,
    text="\u25b8  ENERGY SOURCES  (ID, Type, MaxCap, Start-End, Cost)",
    font=("Constantia", 10, "bold"), bg=PLUM_BG, fg=CHAMPAGNE
).pack(anchor="w")

sources_text = tk.Text(
    main_frame, height=5, font=("Consolas", 11),
    bg=PLUM_CARD, fg=SILK_TEXT, insertbackground="white",
    relief="flat", highlightthickness=1,
    highlightbackground=COGNAC, padx=10, pady=6
)
sources_text.pack(fill="x", pady=(4, 14))
sources_text.insert(
    tk.END,
    "S1, Solar, 50, 6-18, 1.0\n"
    "S2, Hydro, 40, 0-23, 1.5\n"
    "S3, Diesel, 60, 17-23, 3.0"
)

# -- allocate button --
tk.Button(
    main_frame, text="\u25b6  ALLOCATE ENERGY",
    font=("Constantia", 12, "bold"),
    bg=COGNAC, fg="#FFF8F0",
    activebackground=COGNAC_LT, activeforeground="white",
    relief="flat", cursor="hand2", padx=24, pady=10,
    command=allocate_energy
).pack(fill="x", pady=10)

# -- results table --
tk.Label(
    main_frame, text="\u25b8  ALLOCATION RESULTS",
    font=("Constantia", 10, "bold"), bg=PLUM_BG, fg=SILK_DIM
).pack(anchor="w", pady=(10, 0))

columns = ("hour", "A", "B", "C")
tree_alloc = ttk.Treeview(
    main_frame, columns=columns, show="headings",
    height=8, style="Warm.Treeview"
)
for col, header_text in zip(
    columns, ["Hour", "Sector A", "Sector B", "Sector C"]
):
    tree_alloc.heading(col, text=header_text)
    tree_alloc.column(col, width=160, anchor="center")
tree_alloc.pack(fill="x", pady=5)

# -- status bar --
status_label = tk.Label(
    root, text="Ready", font=("Constantia", 9),
    bg=PLUM_BG, fg=SILK_DIM
)
status_label.pack(pady=8)

root.mainloop()
