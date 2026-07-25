# ///////////////////////////////////////////////////////////////
#
#   Q5-A  ++  Tourist Spot Optimizer
#   Heuristic vs Brute Force
#
#   ++ Objective
#      A tourist in Kathmandu has limited time, budget,
#      and interest tags.  Select and order tourist spots
#      to maximise interest match while respecting constraints.
#
#   ++ Technique
#      Two algorithms compared side-by-side:
#        1. Heuristic (Greedy)    O(N^2)
#        2. Brute Force           O(N!)
#
#   ++ Complexity
#      Heuristic    ++  O(N^2)
#      Brute Force  ++  O(N!)
#      Memory       ++  O(N) for both
#
#   ++ Visual Theme  Estate Navy / Champagne (AUTHORITY)
#
# ///////////////////////////////////////////////////////////////

import tkinter as tk
from tkinter import messagebox, ttk
import itertools
import time


# ++ dataset : kathmandu tourist spots ++

spots = [
    {"name": "Pashupatinath",    "lat": 27.7104, "lon": 85.3488,
     "fee": 100, "tags": ["culture", "religious"]},
    {"name": "Swayambhunath",    "lat": 27.7149, "lon": 85.2906,
     "fee": 200, "tags": ["culture", "heritage"]},
    {"name": "Garden of Dreams", "lat": 27.7125, "lon": 85.3170,
     "fee": 150, "tags": ["nature", "relaxation"]},
    {"name": "Chandragiri Hills","lat": 27.6616, "lon": 85.2458,
     "fee": 700, "tags": ["nature", "adventure"]},
    {"name": "Durbar Square",    "lat": 27.7048, "lon": 85.3076,
     "fee": 100, "tags": ["culture", "heritage"]}
]

unique_tags = sorted(list(
    set(tag for spot in spots for tag in spot['tags'])
))


# ++ application class ++

class TouristOptimizerApp:
    """
    Builds the GUI and implements both heuristic and
    brute-force tourist planning algorithms.

    Parameters
    ----------
    root_window : tk.Tk
        The top-level tkinter window.
    """

    def __init__(self, root_window):
        self.root = root_window
        self.root.title("Kathmandu Tour Planner")
        self.root.geometry("1160x810")

        # ++ Estate Navy / Champagne palette
        self.NAVY_BG     = "#2C3E50"
        self.NAVY_CARD   = "#34495E"
        self.OCHRE       = "#A45D3D"
        self.OCHRE_LT    = "#C47050"
        self.CHAMPAGNE   = "#E3D1B4"
        self.SILK_TEXT    = "#D8D0C5"
        self.SILK_DIM    = "#A9B7C0"

        self.root.configure(bg=self.NAVY_BG)

        # ++ header banner
        hdr = tk.Frame(root_window, bg=self.OCHRE, height=56)
        hdr.pack(fill=tk.X)
        hdr.pack_propagate(False)
        tk.Label(
            hdr, text="\u2708  Kathmandu Tour Planner",
            font=("Candara", 18, "bold"),
            bg=self.OCHRE, fg="#FFF8F0"
        ).pack(expand=True)

        # ++ input controls panel
        ctrl_border = tk.Frame(root_window,
                               bg=self.OCHRE, padx=2, pady=2)
        ctrl_border.pack(padx=20, pady=14, fill=tk.X)

        ctrl = tk.Frame(ctrl_border,
                        bg=self.NAVY_CARD, padx=16, pady=12)
        ctrl.pack(fill="both")

        lbl_cfg = dict(bg=self.NAVY_CARD, fg=self.SILK_DIM,
                       font=("Candara", 10))
        ent_cfg = dict(width=10, font=("Candara", 11),
                       bg="#263545", fg="white",
                       insertbackground="white",
                       relief="flat", highlightthickness=1,
                       highlightbackground=self.OCHRE)

        tk.Label(ctrl, text="Time (hrs):", **lbl_cfg
                 ).grid(row=0, column=0, sticky="w")
        self.time_entry = tk.Entry(ctrl, **ent_cfg)
        self.time_entry.insert(0, "10")
        self.time_entry.grid(row=0, column=1, padx=6)

        tk.Label(ctrl, text="Budget (Rs):", **lbl_cfg
                 ).grid(row=0, column=2, sticky="w")
        self.budget_entry = tk.Entry(ctrl, **ent_cfg)
        self.budget_entry.insert(0, "1000")
        self.budget_entry.grid(row=0, column=3, padx=6)

        tk.Label(ctrl, text="Interest 1:", **lbl_cfg
                 ).grid(row=0, column=4, sticky="w")
        self.tag_cb1 = ttk.Combobox(
            ctrl, values=unique_tags, width=12, state="readonly")
        self.tag_cb1.set("culture")
        self.tag_cb1.grid(row=0, column=5, padx=6)

        tk.Label(ctrl, text="Interest 2:", **lbl_cfg
                 ).grid(row=0, column=6, sticky="w")
        self.tag_cb2 = ttk.Combobox(
            ctrl, values=unique_tags, width=12, state="readonly")
        self.tag_cb2.set("nature")
        self.tag_cb2.grid(row=0, column=7, padx=6)

        tk.Button(
            ctrl, text="COMPARE", command=self.calculate,
            bg=self.OCHRE, fg="#FFF8F0",
            font=("Candara", 10, "bold"),
            relief="flat", padx=18, pady=4, cursor="hand2",
            activebackground=self.OCHRE_LT
        ).grid(row=0, column=8, padx=14)

        # ++ content area
        content = tk.Frame(root_window, bg=self.NAVY_BG)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # left: results text
        self.res_box = tk.Text(
            content, font=("Consolas", 10),
            bg=self.NAVY_CARD, fg=self.SILK_TEXT,
            padx=14, pady=14, width=54,
            relief="flat", highlightthickness=2,
            highlightbackground=self.OCHRE
        )
        self.res_box.place(relx=0, rely=0,
                           relwidth=0.48, relheight=1)

        # right: route canvas
        self.canvas = tk.Canvas(
            content, bg=self.NAVY_CARD, highlightthickness=0)
        self.canvas.place(relx=0.52, rely=0,
                          relwidth=0.48, relheight=1)


    # ++ utility : GPS distance

    def get_dist(self, point1, point2):
        """
        Approximate travel distance between two GPS points.

        Parameters
        ----------
        point1 : tuple   (lat, lon)
        point2 : tuple   (lat, lon)

        Returns
        -------
        float   Approximate distance in arbitrary units.
        """
        return ((point1[0] - point2[0]) ** 2
                + (point1[1] - point2[1]) ** 2) ** 0.5 * 100


    # ++ heuristic algorithm

    def heuristic_solve(self, max_time, max_budget, user_tags):
        """
        Greedy heuristic: at each step pick the unvisited
        spot with the highest score.

        Parameters
        ----------
        max_time   : float    Available hours.
        max_budget : float    Budget in Rs.
        user_tags  : list     Preferred interest tags.

        Returns
        -------
        tuple   (path, time_used, budget_used)
        """
        path             = []
        current_position = (27.7000, 85.3000)
        time_used        = 0.0
        budget_used      = 0.0
        available        = spots.copy()

        while available:
            best_spot  = None
            best_score = -1

            for spot in available:
                dist = self.get_dist(
                    current_position, (spot['lat'], spot['lon']))

                if ((time_used + dist + 2 <= max_time)
                        and (budget_used + spot['fee'] <= max_budget)):
                    tag_matches = len(
                        set(user_tags) & set(spot['tags']))
                    score = (tag_matches + 1) / (dist + 0.5)
                    if score > best_score:
                        best_score = score
                        best_spot  = spot

            if best_spot:
                dist = self.get_dist(
                    current_position,
                    (best_spot['lat'], best_spot['lon']))
                time_used        += (dist + 2)
                budget_used      += best_spot['fee']
                path.append(best_spot)
                current_position  = (best_spot['lat'],
                                     best_spot['lon'])
                available.remove(best_spot)
            else:
                break

        return path, time_used, budget_used


    # ++ brute force algorithm

    def brute_force_solve(self, max_time, max_budget, user_tags):
        """
        Exhaustive search over every permutation of every
        subset.  Returns the one with the highest interest.

        Parameters
        ----------
        max_time   : float
        max_budget : float
        user_tags  : list

        Returns
        -------
        list    Best permutation of spots.
        """
        best_path   = []
        max_matches = -1

        for size in range(1, len(spots) + 1):
            for perm in itertools.permutations(spots, size):
                time_used   = 0.0
                budget_used = 0.0
                matches     = 0
                position    = (27.7000, 85.3000)
                valid       = True

                for spot in perm:
                    dist = self.get_dist(
                        position, (spot['lat'], spot['lon']))
                    if ((time_used + dist + 2 <= max_time)
                            and (budget_used + spot['fee']
                                 <= max_budget)):
                        time_used   += (dist + 2)
                        budget_used += spot['fee']
                        matches     += len(
                            set(user_tags) & set(spot['tags']))
                        position     = (spot['lat'], spot['lon'])
                    else:
                        valid = False
                        break

                if valid and matches > max_matches:
                    max_matches = matches
                    best_path   = perm

        return best_path


    # ++ main handler

    def calculate(self):
        """Run both algorithms, time them, update the UI."""
        try:
            max_time   = float(self.time_entry.get())
            max_budget = float(self.budget_entry.get())
            tags       = [self.tag_cb1.get(), self.tag_cb2.get()]

            start_h = time.perf_counter()
            h_path, h_time, h_budget = self.heuristic_solve(
                max_time, max_budget, tags)
            h_elapsed = time.perf_counter() - start_h

            start_bf = time.perf_counter()
            bf_path  = self.brute_force_solve(
                max_time, max_budget, tags)
            bf_elapsed = time.perf_counter() - start_bf

            self.update_results(
                h_path, h_time, h_budget, h_elapsed,
                bf_path, bf_elapsed)
            self.draw_map(h_path)
        except ValueError:
            messagebox.showerror("Error", "Invalid numeric inputs.")


    # ++ results display

    def update_results(self, h_path, h_time, h_budget,
                       h_elapsed, bf_path, bf_elapsed):
        """Format and insert comparison results."""
        self.res_box.delete(1.0, tk.END)

        self.res_box.insert(
            tk.END, "[ HEURISTIC  |  GREEDY ]\n", "tag_h")
        self.res_box.insert(
            tk.END,
            f"Spots: {len(h_path)} | "
            f"Time: {h_time:.2f}h | "
            f"Cost: {h_budget}\n")
        self.res_box.insert(
            tk.END,
            f"Execution: {h_elapsed * 1000:.4f} ms\n\n")

        self.res_box.insert(
            tk.END, "[ BRUTE FORCE  |  OPTIMAL ]\n", "tag_bf")
        self.res_box.insert(
            tk.END, f"Spots: {len(bf_path)}\n")
        self.res_box.insert(
            tk.END,
            f"Execution: {bf_elapsed * 1000:.4f} ms\n\n")

        self.res_box.insert(
            tk.END, "[ DISCUSSION  |  TASK 5 ]\n", "tag_d")
        accuracy = (len(h_path) / len(bf_path) * 100
                    ) if bf_path else 100
        self.res_box.insert(
            tk.END, f"Accuracy: {accuracy:.1f}%\n")
        self.res_box.insert(
            tk.END,
            "Heuristic is O(N^2), Brute Force is O(N!). ")
        self.res_box.insert(
            tk.END,
            "For 5 spots BF is fast; "
            "for 50 it would take years.")

        self.res_box.tag_configure(
            "tag_h", foreground=self.CHAMPAGNE,
            font=("Consolas", 10, "bold"))
        self.res_box.tag_configure(
            "tag_bf", foreground=self.SILK_DIM,
            font=("Consolas", 10, "bold"))
        self.res_box.tag_configure(
            "tag_d", font=("Consolas", 10, "bold"),
            foreground=self.OCHRE_LT)


    # ++ route visualisation

    def draw_map(self, path):
        """
        Draw a simple route diagram on the canvas.

        Parameters
        ----------
        path : list   Ordered list of spot dicts.
        """
        self.canvas.delete("all")
        cx, cy = 50, 150

        self.canvas.create_oval(
            cx - 10, cy - 10, cx + 10, cy + 10,
            fill=self.OCHRE,
            outline=self.CHAMPAGNE, width=2)
        self.canvas.create_text(
            cx, cy + 24, text="START",
            font=("Candara", 8, "bold"),
            fill=self.SILK_TEXT)

        for idx, spot in enumerate(path):
            nx = cx + 135
            ny = 150 + (65 if idx % 2 == 0 else -65)

            self.canvas.create_line(
                cx, cy, nx, ny, arrow=tk.LAST,
                fill=self.SILK_DIM, width=2)
            self.canvas.create_rectangle(
                nx - 10, ny - 10, nx + 10, ny + 10,
                fill=self.OCHRE, outline=self.CHAMPAGNE)
            self.canvas.create_text(
                nx, ny - 22, text=spot['name'],
                font=("Candara", 8, "bold"),
                fill=self.SILK_TEXT)
            cx, cy = nx, ny


# ++ launch

if __name__ == "__main__":
    root = tk.Tk()
    app  = TouristOptimizerApp(root)
    root.mainloop()
