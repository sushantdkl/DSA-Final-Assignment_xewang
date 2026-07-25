# ============================================================
#   Q2  >>  Task 1  :  Maximum Net Power  (3-Node Tree)
# ============================================================
#
#   >> Objective
#      Hydropower stations form a binary tree.  Each node
#      has a net power output (possibly negative).  Find
#      the tree path yielding the highest total power.
#
#   >> Technique
#      Post-order DFS.  At every node compute:
#        - best single-branch extension (for parent)
#        - best "arch" path (left + node + right)
#      Track overall maximum.  Clamp negatives to zero.
#
#   >> Data Structure   Binary tree (HydroNode)
#   >> Algorithm        Modified Kadane on tree paths
#
#   >> Complexity
#      Runtime  ·  O(n)   every node touched once
#      Memory   ·  O(h)   recursion depth = height
#
#   >> Visual Theme     Obsidian Ink / Raw Silk  (LUXURY)
# ============================================================

import tkinter as tk
from tkinter import messagebox


# == hydro station node ==

class HydroNode:
    """Single hydropower station within the network tree."""

    def __init__(self, power: int):
        self.power = power
        self.left  = None
        self.right = None


# == max path sum calculator ==

class MaxPowerCalculator:
    """
    Identify the maximum-sum path through a binary tree
    of hydropower stations using a single DFS traversal.

    Attributes
    ----------
    max_power : int or float
        Running best path sum found so far.
    """

    def __init__(self):
        self.max_power = float('-inf')

    def calculate_max_power(self, node: HydroNode) -> int:
        """
        Reset tracker and run DFS to find the answer.

        Parameters
        ----------
        node : HydroNode
            Root of the hydro network tree.

        Returns
        -------
        int
            Maximum path sum anywhere in the tree.
        """
        self.max_power = float('-inf')
        self._compute_max(node)
        return self.max_power

    def _compute_max(self, node: HydroNode) -> int:
        """Recursive helper returning best single-branch gain."""
        if node is None:
            return 0

        left_gain  = max(self._compute_max(node.left), 0)
        right_gain = max(self._compute_max(node.right), 0)

        through_path_sum = node.power + left_gain + right_gain
        self.max_power   = max(self.max_power, through_path_sum)

        return node.power + max(left_gain, right_gain)


# == gui callback ==

def calculate():
    """Read inputs, construct tree, display result."""
    try:
        root_val  = int(root_entry.get())
        left_val  = int(left_entry.get())
        right_val = int(right_entry.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid integers")
        return

    root_node       = HydroNode(root_val)
    root_node.left  = HydroNode(left_val)
    root_node.right = HydroNode(right_val)

    calculator = MaxPowerCalculator()
    result     = calculator.calculate_max_power(root_node)

    result_label.config(text=f"Max Net Power = {result}")


# ============================================================
#   TKINTER  >>  Obsidian Ink  /  Raw Silk  (LUXURY MINIMAL)
# ============================================================

OBSIDIAN       = "#1A1C20"
OBSIDIAN_LT    = "#24262B"
RAW_SILK       = "#D8D0C5"
COGNAC         = "#9B6A4C"
COGNAC_DEEP    = "#7A5238"
CHAMPAGNE      = "#E3D1B4"
SILK_MUTED     = "#B0A89D"

window = tk.Tk()
window.title("HydroNet  \u2502  3-Node Analysis")
window.geometry("480x560")
window.configure(bg=OBSIDIAN)
window.resizable(False, False)

# >> cognac accent line
tk.Frame(window, bg=COGNAC, height=3).pack(fill="x")
tk.Frame(window, bg=OBSIDIAN, height=28).pack()

# >> title block
tk.Label(
    window, text="HYDRONET",
    font=("Georgia", 22, "bold"), bg=OBSIDIAN, fg=RAW_SILK
).pack()

tk.Label(
    window, text="3-Node Power Path Analysis",
    font=("Georgia", 9), bg=OBSIDIAN, fg=SILK_MUTED
).pack(pady=(2, 20))

# >> input card
card_border = tk.Frame(window, bg=COGNAC, padx=1, pady=1)
card_border.pack(padx=48, fill="x")

card = tk.Frame(card_border, bg=OBSIDIAN_LT, padx=28, pady=20)
card.pack(fill="both")

field_names    = ["Root Node", "Left Child", "Right Child"]
field_defaults = ["1", "2", "3"]


def make_field(parent, label_text, row):
    tk.Label(
        parent, text=label_text.upper(),
        bg=OBSIDIAN_LT, fg=SILK_MUTED,
        font=("Georgia", 9), anchor="w"
    ).grid(row=row, column=0, sticky="w", pady=10, padx=(0, 16))

    entry = tk.Entry(
        parent, width=12, font=("Georgia", 12),
        bg="#2E3036", fg=RAW_SILK, insertbackground=RAW_SILK,
        relief="flat", highlightthickness=1,
        highlightcolor=COGNAC, highlightbackground="#3A3C42"
    )
    entry.grid(row=row, column=1, pady=10)
    return entry


root_entry  = make_field(card, field_names[0], 0)
left_entry  = make_field(card, field_names[1], 1)
right_entry = make_field(card, field_names[2], 2)

root_entry.insert(0, field_defaults[0])
left_entry.insert(0, field_defaults[1])
right_entry.insert(0, field_defaults[2])

# >> compute button
tk.Frame(window, bg=OBSIDIAN, height=18).pack()

tk.Button(
    window, text="\u25b6  COMPUTE",
    font=("Georgia", 11, "bold"),
    bg=COGNAC, fg="#FAF6F0",
    activebackground=COGNAC_DEEP, activeforeground=RAW_SILK,
    relief="flat", padx=36, pady=10, cursor="hand2",
    command=calculate
).pack()

# >> result area
tk.Frame(window, bg=OBSIDIAN, height=18).pack()

res_border = tk.Frame(window, bg=COGNAC, padx=1, pady=1)
res_border.pack(padx=48, fill="x")

res_card = tk.Frame(res_border, bg=OBSIDIAN_LT, height=80)
res_card.pack(fill="both")
res_card.pack_propagate(False)

result_label = tk.Label(
    res_card, text="Waiting for input\u2026",
    font=("Georgia", 18, "bold"), bg=OBSIDIAN_LT, fg=CHAMPAGNE,
    wraplength=360, justify="center"
)
result_label.pack(expand=True)

# >> bottom accent
tk.Frame(window, bg=COGNAC, height=2).pack(side="bottom", fill="x")

window.mainloop()
