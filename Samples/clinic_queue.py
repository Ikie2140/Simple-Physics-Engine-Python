"""
Clinic Queue Management System (reference sample)
-------------------------------------------------
Algorithms used:
  1. Binary min-heap priority queue (heapq): O(log n) insert / call-next.
     Heap key = (priority, ticket_no)  -> lower priority number is served first,
     and ties are broken FIFO by ticket number (arrival order).
  2. Aging: a waiting Regular patient is promoted one level for every
     AGING_MINUTES waited (never above Priority), so they can't starve
     behind a constant stream of higher-priority arrivals. The heap is
     rebuilt with heapify() (O(n)) whenever priorities change.
Storage: a plain pipe-delimited text file, rewritten after every change.
"""
import heapq
import os
import tkinter as tk
from dataclasses import dataclass
from datetime import datetime
from tkinter import ttk, messagebox

DATA_FILE = "clinic_queue.txt"
TIME_FMT = "%Y-%m-%d %H:%M:%S"
AGING_MINUTES = 30

CATEGORIES = {"Emergency": 1, "Priority (Senior/PWD/Pregnant)": 2, "Regular": 3}
LABELS = {1: "Emergency", 2: "Priority", 3: "Regular"}


@dataclass
class Patient:
    ticket: int
    name: str
    age: int
    complaint: str
    base_priority: int
    arrival: datetime
    status: str = "WAITING"   # WAITING / SERVING / DONE / SKIPPED

    def wait_minutes(self):
        return int((datetime.now() - self.arrival).total_seconds() // 60)

    def effective_priority(self):
        """Emergency never changes; others get promoted with waiting time."""
        if self.base_priority == 1:
            return 1
        promotions = self.wait_minutes() // AGING_MINUTES
        return max(2, self.base_priority - promotions)

    def to_line(self):
        return "|".join([str(self.ticket), self.name, str(self.age), self.complaint,
                         str(self.base_priority), self.arrival.strftime(TIME_FMT),
                         self.status])

    @staticmethod
    def from_line(line):
        t, name, age, comp, pr, arr, st = line.rstrip("\n").split("|")
        return Patient(int(t), name, int(age), comp, int(pr),
                       datetime.strptime(arr, TIME_FMT), st)


class QueueManager:
    def __init__(self, path=DATA_FILE):
        self.path = path
        self.patients = {}   # ticket -> Patient
        self.heap = []       # entries: (effective_priority, ticket)
        self.load()

    # ---------- file handling ----------
    def load(self):
        if os.path.exists(self.path):
            with open(self.path, encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        try:
                            p = Patient.from_line(line)
                            self.patients[p.ticket] = p
                        except ValueError:
                            pass  # skip corrupted lines
        self.rebuild_heap()

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            for p in self.patients.values():
                f.write(p.to_line() + "\n")

    # ---------- queue operations ----------
    def rebuild_heap(self):
        """Recompute priorities (aging) and heapify: O(n)."""
        self.heap = [(p.effective_priority(), p.ticket)
                     for p in self.patients.values() if p.status == "WAITING"]
        heapq.heapify(self.heap)

    def next_ticket(self):
        return max(self.patients, default=0) + 1

    def add(self, name, age, complaint, priority):
        clean = lambda s: s.replace("|", "/").strip()
        p = Patient(self.next_ticket(), clean(name), age, clean(complaint),
                    priority, datetime.now())
        self.patients[p.ticket] = p
        heapq.heappush(self.heap, (p.effective_priority(), p.ticket))  # O(log n)
        self.save()
        return p

    def serving(self):
        return next((p for p in self.patients.values() if p.status == "SERVING"), None)

    def call_next(self):
        self.rebuild_heap()  # apply aging before choosing
        if not self.heap:
            return None
        _, ticket = heapq.heappop(self.heap)  # O(log n)
        p = self.patients[ticket]
        p.status = "SERVING"
        self.save()
        return p

    def finish(self, status):
        p = self.serving()
        if p:
            p.status = status
            self.save()
        return p

    def waiting_in_order(self):
        """Waiting patients in the exact order they'll be called."""
        self.rebuild_heap()
        return [self.patients[t] for _, t in sorted(self.heap)]

    def stats(self):
        done = sum(p.status == "DONE" for p in self.patients.values())
        skipped = sum(p.status == "SKIPPED" for p in self.patients.values())
        return done, skipped, len(self.heap)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Clinic Queue Management")
        self.geometry("900x560")
        self.q = QueueManager()
        self.build_ui()
        self.refresh()
        self.auto_refresh()

    def build_ui(self):
        # --- registration form ---
        form = ttk.LabelFrame(self, text="Register Patient", padding=10)
        form.pack(fill="x", padx=10, pady=8)

        self.name_var, self.age_var, self.comp_var = tk.StringVar(), tk.StringVar(), tk.StringVar()
        self.cat_var = tk.StringVar(value="Regular")

        fields = [("Name", self.name_var, 18), ("Age", self.age_var, 5),
                  ("Complaint", self.comp_var, 24)]
        for i, (label, var, w) in enumerate(fields):
            ttk.Label(form, text=label).grid(row=0, column=i * 2, padx=4, sticky="e")
            ttk.Entry(form, textvariable=var, width=w).grid(row=0, column=i * 2 + 1, padx=4)
        ttk.Label(form, text="Category").grid(row=1, column=0, padx=4, pady=6, sticky="e")
        ttk.Combobox(form, textvariable=self.cat_var, values=list(CATEGORIES),
                     state="readonly", width=30).grid(row=1, column=1, columnspan=3, sticky="w", padx=4)
        ttk.Button(form, text="Add to Queue", command=self.add_patient).grid(row=1, column=5, sticky="e")

        # --- now serving ---
        serve = ttk.LabelFrame(self, text="Now Serving", padding=10)
        serve.pack(fill="x", padx=10)
        self.serving_lbl = ttk.Label(serve, text="-", font=("Segoe UI", 14, "bold"))
        self.serving_lbl.pack(side="left")
        for text, cmd in [("Call Next", self.call_next), ("Complete", lambda: self.finish("DONE")),
                          ("No-show / Skip", lambda: self.finish("SKIPPED"))]:
            ttk.Button(serve, text=text, command=cmd).pack(side="right", padx=4)

        # --- waiting list ---
        cols = ("pos", "ticket", "name", "age", "cat", "wait", "complaint")
        heads = ("#", "Ticket", "Name", "Age", "Category", "Waited (min)", "Complaint")
        widths = (40, 60, 160, 50, 100, 90, 300)
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for c, h, w in zip(cols, heads, widths):
            self.tree.heading(c, text=h)
            self.tree.column(c, width=w, anchor="w")
        self.tree.tag_configure("p1", background="#ffd6d6")
        self.tree.tag_configure("p2", background="#fff3cd")
        self.tree.pack(fill="both", expand=True, padx=10, pady=8)

        self.stats_lbl = ttk.Label(self, text="")
        self.stats_lbl.pack(anchor="w", padx=12, pady=(0, 8))

    def add_patient(self):
        name, comp = self.name_var.get().strip(), self.comp_var.get().strip()
        if not name or not comp:
            return messagebox.showwarning("Missing info", "Name and complaint are required.")
        try:
            age = int(self.age_var.get())
            if not 0 <= age <= 120:
                raise ValueError
        except ValueError:
            return messagebox.showwarning("Invalid age", "Enter a valid age (0-120).")
        p = self.q.add(name, age, comp, CATEGORIES[self.cat_var.get()])
        messagebox.showinfo("Registered", f"Ticket #{p.ticket} issued to {p.name}.")
        for v in (self.name_var, self.age_var, self.comp_var):
            v.set("")
        self.cat_var.set("Regular")
        self.refresh()

    def call_next(self):
        if self.q.serving():
            return messagebox.showinfo("Busy", "Complete or skip the current patient first.")
        if not self.q.call_next():
            messagebox.showinfo("Queue empty", "No patients are waiting.")
        self.refresh()

    def finish(self, status):
        if not self.q.finish(status):
            messagebox.showinfo("Nobody serving", "No patient is currently being served.")
        self.refresh()

    def refresh(self):
        s = self.q.serving()
        self.serving_lbl.config(
            text=f"#{s.ticket}  {s.name} ({LABELS[s.base_priority]})" if s else "-")
        self.tree.delete(*self.tree.get_children())
        for i, p in enumerate(self.q.waiting_in_order(), 1):
            eff = p.effective_priority()
            cat = LABELS[p.base_priority] + (" ↑" if eff < p.base_priority else "")
            self.tree.insert("", "end", tags=(f"p{eff}",),
                             values=(i, p.ticket, p.name, p.age, cat, p.wait_minutes(), p.complaint))
        done, skipped, waiting = self.q.stats()
        self.stats_lbl.config(text=f"Waiting: {waiting}   Served: {done}   Skipped: {skipped}"
                                   f"   (↑ = promoted by aging after {AGING_MINUTES} min)")

    def auto_refresh(self):
        self.refresh()
        self.after(30000, self.auto_refresh)  # re-apply aging every 30 s


if __name__ == "__main__":
    App().mainloop()
