import tkinter as tk
from tkinter import ttk, messagebox
from simulation_engine import QueueSimulator

class SimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("9-to-5 Shift Simulator - Passport Office")
        self.root.geometry("850x650")
        self.engine = QueueSimulator()
        
        # Header
        tk.Label(self.root, text="Customer Simulation - Passport Office ( Saddar ) (09:00 AM - 05:00 PM)", font=("Arial", 14, "bold")).pack(pady=10)

        # Input
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=5)
        tk.Label(input_frame, text="Number of Customers:").grid(row=0, column=0, padx=5)
        self.num_entry = tk.Entry(input_frame, width=10)
        self.num_entry.insert(0, "50")
        self.num_entry.grid(row=0, column=1, padx=5)
        tk.Button(input_frame, text="Generate Data", command=self.run_sim, bg="#2c3e50", fg="white").grid(row=0, column=2, padx=10)

        # Table with Day column
        cols = ('Day', 'ID', 'Arrival Time', 'IA', 'Service', 'Wait(Wq)', 'In-System(Ws)')
        self.tree = ttk.Treeview(self.root, columns=cols, show='headings', height=15)
        
        widths = {'Day': 60, 'ID': 60, 'Arrival Time': 120, 'IA': 60, 'Service': 80, 'Wait(Wq)': 100, 'In-System(Ws)': 110}
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=widths[col], anchor="center")
        
        self.tree.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        # Statistics
        stats_frame = tk.LabelFrame(self.root, text="System Performance Metrics", font=("Arial", 10, "bold"), pady=10)
        stats_frame.pack(pady=10, fill=tk.X, padx=20)

        self.wq_label = tk.Label(stats_frame, text="Wq (Avg Wait in Queue): -")
        self.wq_label.grid(row=0, column=0, padx=30, sticky="w")
        
        self.ws_label = tk.Label(stats_frame, text="Ws (Avg Time in System): -")
        self.ws_label.grid(row=0, column=1, padx=30, sticky="w")

        self.lq_label = tk.Label(stats_frame, text="Lq (Avg Queue Length): -")
        self.lq_label.grid(row=1, column=0, padx=30, sticky="w")

        self.ls_label = tk.Label(stats_frame, text="Ls (Avg System Length): -")
        self.ls_label.grid(row=1, column=1, padx=30, sticky="w")

    def run_sim(self):
        try:
            count = int(self.num_entry.get())
            if count <= 0: raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number of customers.")
            return

        for item in self.tree.get_children(): self.tree.delete(item)
            
        data, stats = self.engine.predict_next_customers(count)
        
        for row in data:
            self.tree.insert("", tk.END, values=(
                row["day"], row["id"], row["arrival"], row["ia"], 
                row["service"], row["wait_q"], row["time_s"]
            ))

        self.wq_label.config(text=f"Wq (Avg Wait): {stats['avg_wq']} min")
        self.ws_label.config(text=f"Ws (Avg in System): {stats['avg_ws']} min")
        self.lq_label.config(text=f"Lq (Avg Queue Len): {stats['lq']}")
        self.ls_label.config(text=f"Ls (Avg System Len): {stats['ls']}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimulatorApp(root)
    root.mainloop()