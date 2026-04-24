import tkinter as tk
from tkinter import messagebox
import networkx as nx
import matplotlib.pyplot as plt

class RAGVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Resource Allocation Graph Visualizer")

        self.G = nx.DiGraph()

        # UI Elements
        tk.Label(root, text="Process (P1):").grid(row=0, column=0)
        self.process_entry = tk.Entry(root)
        self.process_entry.grid(row=0, column=1)

        tk.Label(root, text="Resource (R1):").grid(row=1, column=0)
        self.resource_entry = tk.Entry(root)
        self.resource_entry.grid(row=1, column=1)

        tk.Button(root, text="Add Request Edge (P → R)", command=self.add_request).grid(row=2, column=0, columnspan=2)
        tk.Button(root, text="Add Allocation Edge (R → P)", command=self.add_allocation).grid(row=3, column=0, columnspan=2)
        tk.Button(root, text="Show Graph", command=self.draw_graph).grid(row=4, column=0, columnspan=2)
        tk.Button(root, text="Detect Deadlock", command=self.detect_deadlock).grid(row=5, column=0, columnspan=2)

    def add_request(self):
        p = self.process_entry.get()
        r = self.resource_entry.get()
        if p and r:
            self.G.add_edge(p, r, type='request')
            messagebox.showinfo("Success", f"Added request edge: {p} → {r}")
        else:
            messagebox.showerror("Error", "Enter both process and resource")

    def add_allocation(self):
        p = self.process_entry.get()
        r = self.resource_entry.get()
        if p and r:
            self.G.add_edge(r, p, type='allocation')
            messagebox.showinfo("Success", f"Added allocation edge: {r} → {p}")
        else:
            messagebox.showerror("Error", "Enter both process and resource")

    def draw_graph(self):
        pos = nx.spring_layout(self.G)

        edge_colors = []
        for u, v in self.G.edges():
            if self.G[u][v]['type'] == 'request':
                edge_colors.append('blue')
            else:
                edge_colors.append('green')

        nx.draw(self.G, pos, with_labels=True, node_color='lightgray',
                edge_color=edge_colors, node_size=2000, font_size=10)
        plt.title("Resource Allocation Graph\nBlue: Request | Green: Allocation")
        plt.show()

    def detect_deadlock(self):
        try:
            cycles = list(nx.simple_cycles(self.G))
            if cycles:
                messagebox.showwarning("Deadlock Detected", f"Cycle found: {cycles}")
            else:
                messagebox.showinfo("No Deadlock", "No circular wait detected")
        except:
            messagebox.showerror("Error", "Error detecting cycles")


if __name__ == "__main__":
    root = tk.Tk()
    app = RAGVisualizer(root)
    root.mainloop()
