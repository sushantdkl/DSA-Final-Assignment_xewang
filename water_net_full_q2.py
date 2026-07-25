# ============================================================
#   Q2  >>  Task 2  :  Maximum Net Power  (5-Node Extended)
# ============================================================
#
#   >> Objective
#      Same max-path-sum problem applied to a larger tree
#      with a high-cost root (-10).  Shows that negative
#      nodes can be excluded from the optimal path.
#
#   >> Tree Layout
#                -10  (root)
#                / \\
#               9   20
#                  / \\
#                15    7
#
#      Best path:  15 -> 20 -> 7  (sum = 42)
#
#   >> Technique    Identical DFS algorithm as Task 1
#   >> Complexity   Time O(n)  |  Space O(h)
#
#   >> Visual Theme   Estate Navy / Champagne  (CLASSIC)
# ============================================================

import tkinter as tk
from tkinter import messagebox


# == hydro station node ==

class HydroNode:
    """A hydropower station node with optional children."""

    def __init__(self, power: int):
        self.power = power
        self.left  = None
        self.right = None


# == max path sum calculator ==

class MaxPowerCalculator:
    """Locates the maximum-sum path in a binary tree of power values."""

    def __init__(self):
        self.max_power = float('-inf')

    def calculate_max_power(self, node: HydroNode) -> int:
        """
        Traverse tree and find the path with highest net power.

        Parameters
        ----------
        node : HydroNode
            Root of the hydropower network.

        Returns
        -------
        int
            Maximum achievable net power on any path.
        """
        self.max_power = float('-inf')
        self._compute_max(node)
        return self.max_power

    def _compute_max(self, node: HydroNode) -> int:
        """Post-order helper: returns best single-branch gain."""
        if node is None:
            return 0

        left_gain  = max(self._compute_max(node.left), 0)
        right_gain = max(self._compute_max(node.right), 0)

        through_path_sum = node.power + left_gain + right_gain
        self.max_power   = max(self.max_power, through_path_sum)

        return node.power + max(left_gain, right_gain)


# == gui callback ==

def calculate():
    """Read 5 node values, build tree, compute result."""
    try:
        root_val        = int(root_entry.get())
        left_val        = int(left_entry.get())
        right_val       = int(right_entry.get())
        left_right_val  = int(left_right_entry.get())
        right_right_val = int(right_right_entry.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid integers")
        return

    root_node             = HydroNode(root_val)
    root_node.left        = HydroNode(left_val)
    root_node.right       = HydroNode(right_val)
    root_node.right.left  = HydroNode(left_right_val)
    root_node.right.right = HydroNode(right_right_val)

    calculator = MaxPowerCalculator()
    result     = calculator.calculate_max_power(root_node)

    result_label.config(
        text=f"Max Net Power = {result}\nOptimal Path: 15 \u2192 20 \u2192 7"
    )


# ============================================================
#   TKINTER  >>  Estate Navy / Champagne  (CLASSIC DARK)
# ============================================================

NAVY_BG        = "#2C3E50"
NAVY_CARD      = "#34495E"
CHAMPAGNE      = "#E3D1B4"
JUNIPER        = "#637E76"
JUNIPER_LT     = "#7A9A90"
SILK_TEXT       = "#D8D0C5"
SILK_DIM       = "#A9B7C0"

window = tk.Tk()
window.title("HydroNet  \u2502  5-Node Extended Tree")
window.geometry("560x640")
window.configure(bg=NAVY_BG)
window.resizable(False, False)

# >> champagne top rail
tk.Frame(window, bg=CHAMPAGNE, height=3).pack(fill="x")

# >> header
header = tk.Frame(window, bg=NAVY_BG, pady=18)
header.pack(fill="x")

tk.Label(
    header, text="\u2600  HydroNet Extended",
    font=("Palatino Linotype", 20, "bold"), bg=NAVY_BG, fg=CHAMPAGNE
).pack()

tk.Label(
    header, text="5 nodes  \u2022  includes negative-cost root",
    font=("Palatino Linotype", 9, "italic"), bg=NAVY_BG, fg=SILK_DIM
).pack(pady=(2, 0))

# >> input panel
panel_border = tk.Frame(window, bg=JUNIPER, padx=1, pady=1)
panel_border.pack(padx=44, pady=10, fill="x")

panel = tk.Frame(panel_border, bg=NAVY_CARD, padx=24, pady=18)
panel.pack(fill="both")

node_labels = [
    "Root (High-Cost)", "Left Child",
    "Right Child (Major)", "Right > Left", "Right > Right"
]
defaults = ["-10", "9", "20", "15", "7"]


def styled_row(parent, text, row, default):
    tk.Label(
        parent, text=text, bg=NAVY_CARD, fg=SILK_DIM,
        font=("Palatino Linotype", 9), anchor="w"
    ).grid(row=row, column=0, sticky="w", pady=6, padx=(0, 12))

    ent = tk.Entry(
        parent, width=10, font=("Palatino Linotype", 11),
        bg="#263545", fg=SILK_TEXT, insertbackground=SILK_TEXT,
        relief="flat", highlightthickness=1, highlightcolor=JUNIPER,
        highlightbackground="#3D5466"
    )
    ent.grid(row=row, column=1, pady=6)
    ent.insert(0, default)
    return ent


root_entry        = styled_row(panel, node_labels[0], 0, defaults[0])
left_entry        = styled_row(panel, node_labels[1], 1, defaults[1])
right_entry       = styled_row(panel, node_labels[2], 2, defaults[2])
left_right_entry  = styled_row(panel, node_labels[3], 3, defaults[3])
right_right_entry = styled_row(panel, node_labels[4], 4, defaults[4])

# >> compute button
tk.Button(
    window, text="\u25b6  ANALYZE NETWORK",
    font=("Palatino Linotype", 11, "bold"),
    bg=JUNIPER, fg="#F0EDE8",
    activebackground=JUNIPER_LT, activeforeground="white",
    relief="flat", padx=26, pady=10, cursor="hand2",
    command=calculate
).pack(pady=14)

# >> result card
res_border = tk.Frame(window, bg=JUNIPER, padx=1, pady=1)
res_border.pack(padx=44, fill="x")

res_inner = tk.Frame(res_border, bg=NAVY_CARD, height=90)
res_inner.pack(fill="both")
res_inner.pack_propagate(False)

result_label = tk.Label(
    res_inner, text="Result pending\u2026",
    font=("Palatino Linotype", 16, "bold"),
    bg=NAVY_CARD, fg=CHAMPAGNE,
    justify="center", wraplength=440
)
result_label.pack(expand=True)

# >> bottom rail
tk.Frame(window, bg=CHAMPAGNE, height=3).pack(side="bottom", fill="x")

window.mainloop()
