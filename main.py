# Name: Teriyana Mack
# Course: CS 6041 - Theory of Computation
# Term: Fall 2026
# Project: Regex-to-DFA Visualizer
# Track A - Build Something

import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from regex_parser import regex_to_nfa
from dfa import subset_construction
from minimization import minimize_dfa
from equivalence import check_equivalence
from visualizer import draw_automaton


class AutomataApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Regex-to-DFA Visualizer")
        self.root.geometry("1200x850")

        self.nfa = None
        self.dfa = None
        self.minimized = None

        self.trace_path = []
        self.trace_index = 0
        self.trace_result = False

        self.create_interface()

    def create_interface(self):
        heading = ttk.Label(
            self.root,
            text="Regex-to-DFA Visualizer",
            font=("Arial", 22, "bold")
        )
        heading.pack(pady=10)

        subtitle = ttk.Label(
            self.root,
            text="CS 6041 | Theory of Computation | Track A"
        )
        subtitle.pack()

        controls = ttk.Frame(self.root)
        controls.pack(pady=10)

        ttk.Label(
            controls,
            text="Regular Expression:"
        ).grid(row=0, column=0, padx=5)

        self.regex_entry = ttk.Entry(
            controls,
            width=30
        )
        self.regex_entry.grid(row=0, column=1, padx=5)
        self.regex_entry.insert(0, "(a|b)*abb")

        ttk.Button(
            controls,
            text="Generate Automata",
            command=self.generate
        ).grid(row=0, column=2, padx=5)

        ttk.Label(
            controls,
            text="Test String:"
        ).grid(row=1, column=0, pady=10)

        self.string_entry = ttk.Entry(
            controls,
            width=30
        )
        self.string_entry.grid(row=1, column=1)
        self.string_entry.insert(0, "aabb")

        ttk.Button(
            controls,
            text="Test String",
            command=self.test_string
        ).grid(row=1, column=2, padx=5)

        ttk.Button(
            controls,
            text="Next State",
            command=self.next_state
        ).grid(row=1, column=3, padx=5)

        self.result_label = ttk.Label(
            self.root,
            text="Enter a regular expression to begin.",
            font=("Arial", 12)
        )
        self.result_label.pack(pady=5)

        self.figure = Figure(figsize=(12, 4), dpi=100)

        self.ax1 = self.figure.add_subplot(131)
        self.ax2 = self.figure.add_subplot(132)
        self.ax3 = self.figure.add_subplot(133)

        self.figure.tight_layout(pad=2)

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=self.root
        )

        self.canvas.get_tk_widget().pack(
            fill=tk.BOTH,
            expand=True
        )

        self.output = tk.Text(
            self.root,
            height=12,
            font=("Consolas", 10)
        )
        self.output.pack(
            fill=tk.X,
            padx=15,
            pady=10
        )

    def generate(self):
        expression = self.regex_entry.get().strip()

        try:
            self.nfa = regex_to_nfa(expression)
            self.dfa = subset_construction(self.nfa)
            self.minimized = minimize_dfa(self.dfa)

            self.trace_path = []
            self.trace_index = 0

            equivalent, counterexample = check_equivalence(
                self.dfa,
                self.minimized
            )

            self.output.delete("1.0", tk.END)

            self.write("REGULAR EXPRESSION: " + expression)
            self.write("-" * 50)

            self.write(
                "NFA states: " + str(len(self.nfa.states))
            )

            self.write(
                "Original DFA states: "
                + str(len(self.dfa.states))
            )

            self.write(
                "Minimized DFA states: "
                + str(len(self.minimized.states))
            )

            removed = (
                len(self.dfa.states)
                - len(self.minimized.states)
            )

            reduction = (
                removed / len(self.dfa.states)
            ) * 100

            self.write("States removed: " + str(removed))
            self.write(f"State reduction: {reduction:.2f}%")

            self.write("\nEquivalence Verification:")

            if equivalent:
                self.write("The DFAs are equivalent.")
                self.write("The symmetric difference is empty.")
            else:
                self.write("The DFAs are not equivalent.")
                self.write(
                    "Counterexample: " + repr(counterexample)
                )

            self.result_label.config(
                text="Automata generated successfully.",
                foreground="green"
            )

            self.draw_all()

        except ValueError as error:
            messagebox.showerror(
                "Invalid Expression",
                str(error)
            )

    def draw_all(self, active_state=None):
        draw_automaton(
            self.nfa,
            self.ax1,
            "Thompson NFA"
        )

        draw_automaton(
            self.dfa,
            self.ax2,
            "Original DFA"
        )

        draw_automaton(
            self.minimized,
            self.ax3,
            "Minimized DFA",
            active_state
        )

        self.canvas.draw()

    def test_string(self):
        if self.minimized is None:
            messagebox.showwarning(
                "Warning",
                "Generate the automata first."
            )
            return

        text = self.string_entry.get()

        self.trace_path, self.trace_result = (
            self.minimized.trace(text)
        )

        self.trace_index = 0

        result = (
            "ACCEPTED"
            if self.trace_result
            else "REJECTED"
        )

        self.result_label.config(
            text=f"String {repr(text)}: {result}",
            foreground=(
                "green" if self.trace_result else "red"
            )
        )

        self.write("\nString tested: " + repr(text))
        self.write("Result: " + result)

        self.write(
            "State path: " + " -> ".join(self.trace_path)
        )

        self.draw_all(self.trace_path[0])

    def next_state(self):
        if not self.trace_path:
            return

        if self.trace_index < len(self.trace_path) - 1:
            self.trace_index += 1

            current = self.trace_path[self.trace_index]

            self.draw_all(current)

            self.write("Current state: " + current)

        else:
            self.write("End of state trace.")

    def write(self, text):
        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AutomataApp(root)
    root.mainloop()