'''
──────────────────────────────────────────────────────────
    Q5-B  |  Multi-threaded Weather Data Collector
──────────────────────────────────────────────────────────

    Objective
        Fetch real-time weather data for Nepali cities
        via WeatherAPI.  Compare sequential vs parallel
        (threaded) fetching and visualise the latency.

    Technique
        Sequential : loop cities one by one.
        Parallel   : one thread per city, all concurrent.
        Parallel wins because API calls are I/O-bound.

    Complexity
        Sequential  ——  O(N * latency)
        Parallel    ——  O(latency)
        Memory      ——  O(N) threads for parallel

    Concepts
        threading.Thread, threading.Lock,
        time.perf_counter, bar chart on Tkinter Canvas

    Visual Theme  ——  Obsidian Ink / Frosted Juniper
'''

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import requests
import time


# —— configuration ——

API_KEY = "5a912e47afdd479eb39154741260302"
CITIES  = ["Kathmandu", "Pokhara", "Biratnagar",
           "Nepalgunj, NP", "Dhangadhi"]


# —— application class ——

class WeatherApp:
    # Multi-threaded weather dashboard: fetch data for
    # Nepali cities, show it in a table, benchmark
    # sequential vs parallel latency.
    #
    # Parameters
    # ----------
    # root_window : tk.Tk   — the top-level tkinter window.

    def __init__(self, root_window):
        self.root = root_window
        self.root.title("Weather Collector  \u2502  Threaded")
        self.root.geometry("1160x720")

        # —— Obsidian Ink / Frosted Juniper palette
        OBSIDIAN_BG    = "#1A1C20"
        OBSIDIAN_CARD  = "#22252A"
        JUNIPER        = "#637E76"
        JUNIPER_LT     = "#7A9A90"
        SILK_TEXT       = "#D8D0C5"
        SILK_DIM       = "#B0A89D"

        self.root.configure(bg=OBSIDIAN_BG)
        self.gui_lock = threading.Lock()

        # —— header banner
        hdr = tk.Frame(root_window, bg=JUNIPER, height=58)
        hdr.pack(fill=tk.X)
        hdr.pack_propagate(False)
        tk.Label(
            hdr, text="\u2601  Parallel Weather Collector",
            font=("Cambria", 18, "bold"),
            bg=JUNIPER, fg="#F0EDE8"
        ).pack(expand=True)

        # —— fetch button
        self.fetch_btn = tk.Button(
            root_window, text="START DATA COLLECTION",
            command=self.start_fetching,
            bg="#4A6B62", fg="#F0EDE8",
            font=("Cambria", 11, "bold"),
            padx=30, pady=10, relief="flat", cursor="hand2",
            activebackground=JUNIPER
        )
        self.fetch_btn.pack(pady=16)

        # —— dashboard layout
        dash = tk.Frame(root_window, bg=OBSIDIAN_BG)
        dash.pack(fill=tk.BOTH, expand=True, padx=24, pady=10)

        # left : weather table
        tbl_border = tk.Frame(dash, bg=JUNIPER, padx=2, pady=2)
        tbl_border.place(relx=0, rely=0,
                         relwidth=0.52, relheight=0.92)

        tbl_inner = tk.Frame(tbl_border,
                             bg=OBSIDIAN_CARD, padx=10, pady=10)
        tbl_inner.pack(fill="both", expand=True)

        tk.Label(
            tbl_inner, text="Weather Results",
            bg=OBSIDIAN_CARD, fg=SILK_DIM,
            font=("Cambria", 10, "bold")
        ).pack(anchor="w")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Jun.Treeview",
                        background=OBSIDIAN_CARD,
                        foreground=SILK_TEXT,
                        fieldbackground=OBSIDIAN_CARD,
                        font=("Cambria", 10), rowheight=24)
        style.configure("Jun.Treeview.Heading",
                        background=JUNIPER, foreground="white",
                        font=("Cambria", 10, "bold"))
        style.map("Jun.Treeview",
                  background=[("selected", JUNIPER_LT)])

        columns = ("City", "Temp", "Humidity", "Pressure")
        self.tree = ttk.Treeview(
            tbl_inner, columns=columns,
            show="headings", style="Jun.Treeview"
        )
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.pack(fill=tk.BOTH, expand=True)

        # right : latency chart
        chart_border = tk.Frame(dash,
                                bg=JUNIPER, padx=2, pady=2)
        chart_border.place(relx=0.55, rely=0,
                           relwidth=0.45, relheight=0.92)

        chart_inner = tk.Frame(chart_border,
                               bg=OBSIDIAN_CARD, padx=10, pady=10)
        chart_inner.pack(fill="both", expand=True)

        tk.Label(
            chart_inner, text="Latency Comparison (ms)",
            bg=OBSIDIAN_CARD, fg=SILK_DIM,
            font=("Cambria", 10, "bold")
        ).pack(anchor="w")

        self.canvas = tk.Canvas(
            chart_inner, bg=OBSIDIAN_CARD, highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self._JUNIPER     = JUNIPER
        self._JUNIPER_LT  = JUNIPER_LT
        self._SILK_TEXT    = SILK_TEXT


    # —— thread worker ——

    def fetch_city_worker(self, city):
        # Thread-safe: fetch weather for one city, insert
        # into the table.
        #
        # Parameters
        # ----------
        # city : str   — City name for the API query.
        try:
            url = (f"http://api.weatherapi.com/v1/current.json"
                   f"?key={API_KEY}&q={city}")
            response = requests.get(url, timeout=7).json()

            temperature = f"{response['current']['temp_c']}C"
            humidity    = f"{response['current']['humidity']}%"
            pressure    = (f"{response['current']['pressure_mb']}"
                           f" hPa")

            with self.gui_lock:
                self.tree.insert(
                    "", tk.END,
                    values=(city, temperature,
                            humidity, pressure))
        except Exception:
            with self.gui_lock:
                self.tree.insert(
                    "", tk.END,
                    values=(city, "Error", "---", "---"))


    # —— fetch trigger ——

    def start_fetching(self):
        # Reset UI, kick off benchmark in background.
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.canvas.delete("all")

        self.fetch_btn.config(state=tk.DISABLED,
                              text="COLLECTING...")
        threading.Thread(
            target=self.run_benchmark, daemon=True).start()


    # —— benchmark logic ——

    def run_benchmark(self):
        # Sequential vs parallel timing, then update chart.
        start_seq = time.perf_counter()
        for city in CITIES:
            try:
                requests.get(
                    f"http://api.weatherapi.com/v1/current.json"
                    f"?key={API_KEY}&q={city}",
                    timeout=7)
            except Exception:
                pass
        sequential_ms = (
            time.perf_counter() - start_seq) * 1000

        start_par = time.perf_counter()
        threads = [
            threading.Thread(
                target=self.fetch_city_worker, args=(city,))
            for city in CITIES
        ]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        parallel_ms = (
            time.perf_counter() - start_par) * 1000

        self.root.after(0, lambda: self.draw_detailed_chart(
            sequential_ms, parallel_ms))
        self.root.after(0, lambda: self.fetch_btn.config(
            state=tk.NORMAL, text="START DATA COLLECTION"))


    # —— chart drawing ——

    def draw_detailed_chart(self, seq_time, par_time):
        # Side-by-side bar chart comparing latency.
        #
        # Parameters
        # ----------
        # seq_time : float   — Sequential elapsed ms.
        # par_time : float   — Parallel elapsed ms.
        self.canvas.delete("all")
        canvas_width  = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()

        max_val = max(seq_time, par_time)
        base_y  = canvas_height - 60
        scale   = ((canvas_height - 120) / max_val
                   if max_val > 0 else 1)

        bar_width = 80
        x_seq     = canvas_width * 0.25
        x_par     = canvas_width * 0.65

        # sequential bar
        height_seq = seq_time * scale
        self.canvas.create_rectangle(
            x_seq, base_y - height_seq,
            x_seq + bar_width, base_y,
            fill=self._JUNIPER,
            outline="#4A6B62", width=2)
        self.canvas.create_text(
            x_seq + bar_width / 2, base_y + 25,
            text="Sequential",
            font=("Cambria", 10, "bold"),
            fill=self._SILK_TEXT)
        self.canvas.create_text(
            x_seq + bar_width / 2,
            base_y - height_seq - 15,
            text=f"{int(seq_time)} ms",
            font=("Cambria", 9, "bold"),
            fill=self._JUNIPER)

        # parallel bar
        height_par = par_time * scale
        self.canvas.create_rectangle(
            x_par, base_y - height_par,
            x_par + bar_width, base_y,
            fill=self._JUNIPER_LT,
            outline=self._JUNIPER, width=2)
        self.canvas.create_text(
            x_par + bar_width / 2, base_y + 25,
            text="Parallel",
            font=("Cambria", 10, "bold"),
            fill=self._SILK_TEXT)
        self.canvas.create_text(
            x_par + bar_width / 2,
            base_y - height_par - 15,
            text=f"{int(par_time)} ms",
            font=("Cambria", 9, "bold"),
            fill=self._JUNIPER_LT)


# —— launch ——

if __name__ == "__main__":
    root = tk.Tk()
    app  = WeatherApp(root)
    root.mainloop()
