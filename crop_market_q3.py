# *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *
#
#   Q3  ··  AgriTrade Optimizer : Max Profit with K Trades
#
#   ·· Objective
#      A farmer logs daily commodity prices (NPR).  Given
#      a ceiling of K buy-sell transactions, compute the
#      maximum profit.
#
#   ·· Technique
#      Dynamic Programming with two state arrays:
#        buy[t]  = best balance after the t-th BUY
#        sell[t] = best balance after the t-th SELL
#      When K >= n/2, every upward swing is capturable
#      with a greedy scan.
#
#   ·· Complexity
#      Runtime  ·  O(n * K) or O(n) when K >= n/2
#      Memory   ·  O(K)
#
#   ·· Visual Theme   Petrified Wood / Raw Silk (ARTISAN)
#
# *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *

import tkinter as tk
from tkinter import ttk, messagebox


# ·· max trading profit ··

def max_profit(max_trades: int, daily_prices: list[int]) -> int:
    """
    Maximum profit from at most *max_trades* buy-sell cycles.

    Parameters
    ----------
    max_trades : int
        Cap on complete transactions.
    daily_prices : list[int]
        Chronological prices in NPR.

    Returns
    -------
    int
        Best achievable profit.
    """

    if not daily_prices or max_trades == 0:
        return 0

    num_days = len(daily_prices)

    # fast greedy when trades unlimited
    if max_trades >= num_days // 2:
        total_profit = 0
        for day in range(1, num_days):
            if daily_prices[day] > daily_prices[day - 1]:
                total_profit += daily_prices[day] - daily_prices[day - 1]
        return total_profit

    # DP state arrays
    buy  = [-float('inf')] * (max_trades + 1)
    sell = [0] * (max_trades + 1)

    for price in daily_prices:
        for t in range(1, max_trades + 1):
            buy[t]  = max(buy[t],  sell[t - 1] - price)
            sell[t] = max(sell[t], buy[t] + price)

    return sell[max_trades]


# ·· gui callback ··

def calculate_profit():
    """Validate input, run DP, update the display."""
    try:
        k = int(trades_entry.get())
        prices_str = prices_entry.get()
        prices = [
            int(p.replace(",", "").strip())
            for p in prices_str.split(",")
            if p.strip()
        ]
        if not prices:
            raise ValueError("Empty prices")

        profit = max_profit(k, prices)

        result_label.config(text=f"NPR {profit:,}", fg=OCHRE)
        status_label.config(text="Computation complete.", fg=SAGE_DIM)
    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numbers.\nFormat: 2000,4000,1000"
        )
        status_label.config(text="Error: invalid input.", fg="#A45D3D")


# *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *
#   TKINTER  ··  Petrified Wood / Raw Silk  (ARTISAN)
# *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *  *

WOOD_BG       = "#5A4D41"
WOOD_CARD     = "#6B5D50"
SILK_BG       = "#D8D0C5"
SILK_CARD     = "#EDE8E0"
OCHRE         = "#A45D3D"
OCHRE_DEEP    = "#8B4D30"
SAGE_DIM      = "#70827D"
TEXT_DARK     = "#2A2420"
TEXT_MID      = "#6B5D50"

root = tk.Tk()
root.title("AgriTrade  \u2502  Profit Engine")
root.geometry("540x580")
root.configure(bg=SILK_BG)

# ·· ochre top stripe
tk.Frame(root, bg=OCHRE, height=4).pack(fill="x")

# ·· header
hdr = tk.Frame(root, bg=SILK_BG, pady=16)
hdr.pack(fill="x")

tk.Label(
    hdr, text="\u25c8  AGRITRADE PROFIT ENGINE",
    font=("Garamond", 17, "bold"), bg=SILK_BG, fg=WOOD_BG
).pack()

tk.Label(
    hdr, text="Dynamic Programming  |  K-Transaction Limit",
    font=("Garamond", 9), bg=SILK_BG, fg=TEXT_MID
).pack(pady=(2, 0))

# ·· body frame
body = tk.Frame(root, bg=SILK_BG, padx=40, pady=6)
body.pack(fill="both", expand=True)

# max trades
tk.Label(
    body, text="MAX TRADES (K)", font=("Garamond", 10, "bold"),
    bg=SILK_BG, fg=WOOD_BG
).pack(anchor="w")

trades_entry = tk.Entry(
    body, font=("Garamond", 12), bg="white",
    fg=TEXT_DARK, insertbackground=TEXT_DARK, relief="solid",
    bd=1, highlightthickness=1, highlightbackground=SAGE_DIM
)
trades_entry.pack(fill="x", pady=(4, 14), ipady=6)
trades_entry.insert(0, "2")

# price sequence
tk.Label(
    body, text="PRICE SEQUENCE  (comma separated)",
    font=("Garamond", 10, "bold"), bg=SILK_BG, fg=WOOD_BG
).pack(anchor="w")

prices_entry = tk.Entry(
    body, font=("Garamond", 12), bg="white",
    fg=TEXT_DARK, insertbackground=TEXT_DARK, relief="solid",
    bd=1, highlightthickness=1, highlightbackground=SAGE_DIM
)
prices_entry.pack(fill="x", pady=(4, 20), ipady=6)
prices_entry.insert(0, "2000,4000,1000")

# ·· compute button
tk.Button(
    body, text="\u25b6  CALCULATE PROFIT",
    font=("Garamond", 11, "bold"),
    bg=OCHRE, fg="#FFF8F0",
    activebackground=OCHRE_DEEP, activeforeground="white",
    relief="flat", cursor="hand2", pady=10, command=calculate_profit
).pack(fill="x")

# ·· result panel
res_border = tk.Frame(body, bg=OCHRE, padx=2, pady=2)
res_border.pack(fill="x", pady=20)

res_panel = tk.Frame(res_border, bg=SILK_CARD, pady=24)
res_panel.pack(fill="both")

tk.Label(
    res_panel, text="ESTIMATED PROFIT",
    font=("Garamond", 9), bg=SILK_CARD, fg=TEXT_MID
).pack()

result_label = tk.Label(
    res_panel, text="NPR 0",
    font=("Garamond", 26, "bold"), bg=SILK_CARD, fg=WOOD_BG,
    wraplength=420, justify="center"
)
result_label.pack(pady=(6, 0))

# ·· status
status_label = tk.Label(
    root, text="Ready", font=("Garamond", 9),
    bg=SILK_BG, fg=TEXT_MID
)
status_label.pack(side="bottom", pady=6)

tk.Frame(root, bg=OCHRE, height=3).pack(side="bottom", fill="x")

root.mainloop()
