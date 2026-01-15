import tkinter as tk
from tkinter import messagebox

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

x = sp.symbols('x')
transformations = (
    standard_transformations
    + (implicit_multiplication_application, convert_xor)
)
def plot_function():
    expr_text = function_entry.get()

    try:
        expr = parse_expr(expr_text, transformations=transformations)
        f = sp.lambdify(x, expr, modules=["numpy"])

        x_vals = np.linspace(-10, 10, 2000)
        y_vals = f(x_vals)

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot(x_vals, y_vals, label=f"y = {expr}")

        ax.spines['bottom'].set_position('zero')
        ax.spines['left'].set_position('zero')
        ax.spines['bottom'].set_color('red')
        ax.spines['left'].set_color('red')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        ax.xaxis.set_tick_params(color='red')
        ax.yaxis.set_tick_params(color='red')

        ax.grid(True)
        ax.legend()
        ax.set_title("Function Plotter")

        plt.show()

    except Exception as e:
        messagebox.showerror("Error", f"Invalid function\n\n{e}")

def calculate():
    expr_text = calc_entry.get()

    try:
        expr = parse_expr(expr_text, transformations=transformations)
        result = expr.evalf()
        result_label.config(text=f"Result: {result}")
    except Exception as e:
        messagebox.showerror("Error", f"Invalid calculation\n\n{e}")


app = tk.Tk()
app.title("Math Tool")
app.geometry("400x300")
app.resizable(False, False)

plot_frame = tk.LabelFrame(app, text="Function Plotter", padx=10, pady=10)
plot_frame.pack(fill="x", padx=10, pady=10)

function_entry = tk.Entry(plot_frame, width=30)
function_entry.pack(side="left", padx=5)
function_entry.insert(0, "5sin^2(x)")

plot_button = tk.Button(plot_frame, text="Plot", command=plot_function)
plot_button.pack(side="left")


calc_frame = tk.LabelFrame(app, text="Calculator", padx=10, pady=10)
calc_frame.pack(fill="x", padx=10, pady=10)

calc_entry = tk.Entry(calc_frame, width=30)
calc_entry.pack(padx=5)
calc_entry.insert(0, "5 + 3 * 2")

calc_button = tk.Button(calc_frame, text="Calculate", command=calculate)
calc_button.pack(pady=5)

result_label = tk.Label(calc_frame, text="Result:")
result_label.pack()

app.mainloop()
