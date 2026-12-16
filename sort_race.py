"""
Sorting Race: an interactive sorting algorithm visualizer.

Pick two sorting algorithms, generate a list, and watch them race side by side.
Bars are highlighted as they are compared and swapped, and live counters show
how much work each algorithm does.

Run:  python sort_race.py      (uses only the Python standard library)
"""

import random
import tkinter as tk
from tkinter import ttk

# ---------------------------------------------------------------------------
# Sorting algorithms written as generators.
# Each one sorts `a` in place and yields an event after every step:
#   ("compare", i, j)  two positions being compared
#   ("swap", i, j)     two positions swapped
#   ("set", i, value)  one position overwritten (used by merge sort)
#   ("done",)          finished
# ---------------------------------------------------------------------------

def bubble_sort(a):
    n = len(a)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            yield ("compare", i, i + 1)
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
                yield ("swap", i, i + 1)
        if not swapped:          # already sorted: stop early
            break
    yield ("done",)


def selection_sort(a):
    n = len(a)
    for start in range(n - 1):
        smallest = start
        for i in range(start + 1, n):
            yield ("compare", smallest, i)
            if a[i] < a[smallest]:
                smallest = i
        if smallest != start:
            a[start], a[smallest] = a[smallest], a[start]
            yield ("swap", start, smallest)
    yield ("done",)


def insertion_sort(a):
    for i in range(1, len(a)):
        j = i
        while j > 0:
            yield ("compare", j - 1, j)
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                yield ("swap", j - 1, j)
                j -= 1
            else:
                break
    yield ("done",)


def merge_sort(a):
    def sort(lo, hi):                     # sorts a[lo:hi] recursively
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        yield from sort(lo, mid)
        yield from sort(mid, hi)
        merged, i, j = [], lo, mid
        while i < mid and j < hi:
            yield ("compare", i, j)
            if a[i] <= a[j]:
                merged.append(a[i]); i += 1
            else:
                merged.append(a[j]); j += 1
        merged.extend(a[i:mid])
        merged.extend(a[j:hi])
        for k, value in enumerate(merged):
            a[lo + k] = value
            yield ("set", lo + k, value)
    yield from sort(0, len(a))
    yield ("done",)


def quick_sort(a):
    def sort(lo, hi):                     # sorts a[lo..hi] inclusive
        if lo >= hi:
            return
        pivot = a[hi]
        i = lo
        for j in range(lo, hi):
            yield ("compare", j, hi)
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                yield ("swap", i, j)
                i += 1
        a[i], a[hi] = a[hi], a[i]
        yield ("swap", i, hi)
        yield from sort(lo, i - 1)
        yield from sort(i + 1, hi)
    yield from sort(0, len(a) - 1)
    yield ("done",)


ALGORITHMS = {
    "Bubble Sort":    (bubble_sort,    "O(n²)",       "O(n)"),
    "Selection Sort": (selection_sort, "O(n²)",       "O(n²)"),
    "Insertion Sort": (insertion_sort, "O(n²)",       "O(n)"),
    "Merge Sort":     (merge_sort,     "O(n log n)",  "O(n log n)"),
    "Quick Sort":     (quick_sort,     "O(n log n)*", "O(n log n)"),
}

LIST_TYPES = ["Random", "Nearly sorted", "Reversed"]

BAR = "#8aa4c8"
COMPARE = "#f2a600"
SWAP = "#ec4647"
DONE = "#00a888"


def make_list(size, kind):
    values = list(range(1, size + 1))
    if kind == "Random":
        random.shuffle(values)
    elif kind == "Reversed":
        values.reverse()
    elif kind == "Nearly sorted":
        for _ in range(max(1, size // 10)):          # a few random swaps
            i, j = random.randrange(size), random.randrange(size)
            values[i], values[j] = values[j], values[i]
    return values


class Lane:
    """One algorithm's panel: its canvas, its list, and its counters."""

    def __init__(self, parent, title_var):
        self.frame = ttk.Frame(parent, padding=6)
        self.title = ttk.Label(self.frame, textvariable=title_var, font=("Helvetica", 14, "bold"))
        self.title.pack(anchor="w")
        self.canvas = tk.Canvas(self.frame, width=460, height=260, bg="white", highlightthickness=1,
                                highlightbackground="#cccccc")
        self.canvas.pack(fill="both", expand=True, pady=4)
        self.stats = tk.StringVar(value="Comparisons: 0    Swaps/writes: 0")
        ttk.Label(self.frame, textvariable=self.stats).pack(anchor="w")
        self.reset([])

    def reset(self, values):
        self.values = list(values)
        self.steps = None
        self.comparisons = 0
        self.swaps = 0
        self.finished = False
        self.finish_order = None
        self.draw()

    def start(self, algorithm):
        self.steps = algorithm(self.values)

    def step(self):
        """Advance one step. Returns True while still running."""
        if self.finished or self.steps is None:
            return False
        event = next(self.steps)
        kind = event[0]
        highlight = {}
        if kind == "compare":
            self.comparisons += 1
            highlight = {event[1]: COMPARE, event[2]: COMPARE}
        elif kind == "swap":
            self.swaps += 1
            highlight = {event[1]: SWAP, event[2]: SWAP}
        elif kind == "set":
            self.swaps += 1
            highlight = {event[1]: SWAP}
        elif kind == "done":
            self.finished = True
        self.stats.set(f"Comparisons: {self.comparisons}    Swaps/writes: {self.swaps}")
        self.draw(highlight)
        return not self.finished

    def draw(self, highlight=None):
        highlight = highlight or {}
        c = self.canvas
        c.delete("all")
        if not self.values:
            return
        w = int(c.winfo_width()) if c.winfo_width() > 1 else 460
        h = int(c.winfo_height()) if c.winfo_height() > 1 else 260
        n = len(self.values)
        top = max(self.values)
        bar_w = w / n
        for i, v in enumerate(self.values):
            colour = DONE if self.finished else highlight.get(i, BAR)
            x0 = i * bar_w + 1
            y0 = h - (v / top) * (h - 10)
            c.create_rectangle(x0, y0, x0 + bar_w - 2, h, fill=colour, outline="")
        if self.finish_order:
            label = "🏆 1st place" if self.finish_order == 1 else "2nd place"
            c.create_text(10, 10, anchor="nw", text=label, font=("Helvetica", 13, "bold"))


class SortRaceApp:
    def __init__(self, root):
        self.root = root
        root.title("Sorting Race")
        self.running = False
        self.after_id = None
        self.places = 0

        controls = ttk.Frame(root, padding=8)
        controls.pack(fill="x")

        self.algo_a = tk.StringVar(value="Bubble Sort")
        self.algo_b = tk.StringVar(value="Merge Sort")
        ttk.Label(controls, text="Left:").grid(row=0, column=0, sticky="w")
        ttk.Combobox(controls, textvariable=self.algo_a, values=list(ALGORITHMS), state="readonly",
                     width=15).grid(row=0, column=1, padx=4)
        ttk.Label(controls, text="Right:").grid(row=0, column=2, sticky="w")
        ttk.Combobox(controls, textvariable=self.algo_b, values=list(ALGORITHMS), state="readonly",
                     width=15).grid(row=0, column=3, padx=4)

        self.kind = tk.StringVar(value="Random")
        ttk.Label(controls, text="List:").grid(row=0, column=4, sticky="w")
        ttk.Combobox(controls, textvariable=self.kind, values=LIST_TYPES, state="readonly",
                     width=13).grid(row=0, column=5, padx=4)

        self.size = tk.IntVar(value=30)
        ttk.Label(controls, text="Size:").grid(row=1, column=0, sticky="w", pady=6)
        ttk.Scale(controls, from_=5, to=80, variable=self.size, orient="horizontal",
                  command=lambda _=None: self.size_label.set(str(self.size.get()))).grid(row=1, column=1, sticky="ew")
        self.size_label = tk.StringVar(value="30")
        ttk.Label(controls, textvariable=self.size_label, width=3).grid(row=1, column=2, sticky="w")

        self.speed = tk.IntVar(value=60)
        ttk.Label(controls, text="Speed:").grid(row=1, column=3, sticky="e")
        ttk.Scale(controls, from_=1, to=100, variable=self.speed, orient="horizontal").grid(row=1, column=4,
                                                                                         columnspan=2, sticky="ew")

        buttons = ttk.Frame(root, padding=(8, 0))
        buttons.pack(fill="x")
        ttk.Button(buttons, text="New list", command=self.new_list).pack(side="left")
        self.start_btn = ttk.Button(buttons, text="▶ Start race", command=self.toggle)
        self.start_btn.pack(side="left", padx=6)
        ttk.Button(buttons, text="Step", command=self.single_step).pack(side="left")

        self.title_a = tk.StringVar()
        self.title_b = tk.StringVar()
        lanes = ttk.Frame(root, padding=4)
        lanes.pack(fill="both", expand=True)
        self.lane_a = Lane(lanes, self.title_a)
        self.lane_b = Lane(lanes, self.title_b)
        self.lane_a.frame.pack(side="left", fill="both", expand=True)
        self.lane_b.frame.pack(side="left", fill="both", expand=True)

        self.message = tk.StringVar(value="Pick two algorithms, make a list, and press Start.")
        ttk.Label(root, textvariable=self.message, padding=8, font=("Helvetica", 12)).pack(anchor="w")

        legend = ttk.Frame(root, padding=(8, 0, 8, 8))
        legend.pack(anchor="w")
        for text, colour in (("Comparing", COMPARE), ("Swapping / writing", SWAP), ("Sorted", DONE)):
            tk.Label(legend, text="  ", bg=colour).pack(side="left")
            ttk.Label(legend, text=" " + text + "    ").pack(side="left")

        self.algo_a.trace_add("write", lambda *_: self.new_list(keep=True))
        self.algo_b.trace_add("write", lambda *_: self.new_list(keep=True))
        root.after(100, self.new_list)

    # --- actions ----------------------------------------------------------

    def new_list(self, keep=False):
        self.stop()
        if not keep or not getattr(self, "base", None):
            self.base = make_list(int(self.size.get()), self.kind.get())
        for lane, var, name in ((self.lane_a, self.title_a, self.algo_a.get()),
                                (self.lane_b, self.title_b, self.algo_b.get())):
            _, worst, best = ALGORITHMS[name]
            var.set(f"{name}   (worst {worst}, best {best})")
            lane.reset(self.base)          # both lanes get the SAME starting list
        self.places = 0
        self.prepared = False
        self.message.set("Ready. Both sides start from the same list.")

    def prepare(self):
        if not self.prepared:
            self.lane_a.start(ALGORITHMS[self.algo_a.get()][0])
            self.lane_b.start(ALGORITHMS[self.algo_b.get()][0])
            self.prepared = True

    def toggle(self):
        if self.running:
            self.stop()
            self.message.set("Paused.")
        else:
            if self.lane_a.finished and self.lane_b.finished:
                self.new_list(keep=True)
            self.prepare()
            self.running = True
            self.start_btn.config(text="⏸ Pause")
            self.message.set("Racing...")
            self.tick()

    def stop(self):
        self.running = False
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        if hasattr(self, "start_btn"):
            self.start_btn.config(text="▶ Start race")

    def single_step(self):
        self.stop()
        self.prepare()
        self.advance()

    def advance(self):
        still_a = self.lane_a.step()
        still_b = self.lane_b.step()
        for lane in (self.lane_a, self.lane_b):
            if lane.finished and lane.finish_order is None:
                self.places += 1
                lane.finish_order = self.places
                lane.draw()
        if not still_a and not still_b:
            self.stop()
            self.announce()
        return still_a or still_b

    def tick(self):
        if not self.running:
            return
        if self.advance():
            delay = int(205 - self.speed.get() * 2)     # speed 1 -> slow, 100 -> fast
            self.after_id = self.root.after(max(5, delay), self.tick)

    def announce(self):
        a, b = self.lane_a, self.lane_b
        work_a = a.comparisons + a.swaps
        work_b = b.comparisons + b.swaps
        if work_a == work_b:
            self.message.set("It's a tie!")
            return
        winner, loser = (a, b) if work_a < work_b else (b, a)
        wname = self.algo_a.get() if winner is a else self.algo_b.get()
        ratio = max(work_a, work_b) / max(1, min(work_a, work_b))
        self.message.set(f"{wname} wins! It did {ratio:.1f}x less work "
                         f"({min(work_a, work_b)} vs {max(work_a, work_b)} steps).")


if __name__ == "__main__":
    root = tk.Tk()
    SortRaceApp(root)
    root.mainloop()
