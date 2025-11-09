import tkinter as tk
from tkinter import ttk, messagebox
import time, random, pandas as pd
import matplotlib.pyplot as plt

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        L, R = arr[:mid], arr[mid:]
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        while i < len(L) and j < len(R):
            arr[k] = L[i] if L[i] < R[j] else R[j]
            if L[i] < R[j]:
                i += 1
            else:
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]; i += 1; k += 1
        while j < len(R):
            arr[k] = R[j]; j += 1; k += 1
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def linear_search(arr, x):
    for i in range(len(arr)):
        if arr[i] == x:
            return i
    return -1

def binary_search(arr, x):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high)//2
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def recommend_algorithm(problem_type, input_size, data_order, priority):
    if problem_type == "Sorting":
        if input_size <= 50:
            algo = "Insertion Sort (best for small datasets)"
        elif data_order == "Nearly Sorted":
            algo = "Insertion Sort (efficient for nearly sorted data)"
        elif data_order == "Sorted":
            algo = "Bubble Sort (few or no swaps needed)"
        elif priority == "Speed":
            algo = "Quick Sort (fast average-case performance)"
        elif priority == "Memory":
            algo = "Merge Sort (stable, predictable runtime)"
        else:
            algo = "Quick Sort or Merge Sort (general purpose)"
    elif problem_type == "Searching":
        if data_order == "Unsorted":
            algo = "Linear Search (works on unsorted data)"
        elif data_order == "Sorted":
            algo = "Binary Search (O(log n) performance)"
        else:
            algo = "Binary Search (after sorting)"
    else:
        algo = "Invalid problem type"
    return algo

def show_performance_graph():
    sizes = [100, 500, 1000, 3000]
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort
    }
    results = []
    for size in sizes:
        arr = [random.randint(0, 10000) for _ in range(size)]
        for name, func in algorithms.items():
            data = arr.copy()
            start = time.time()
            func(data)
            end = time.time()
            results.append((name, size, round(end - start, 5)))
    df = pd.DataFrame(results, columns=["Algorithm", "Input Size", "Time (s)"])

    plt.figure(figsize=(7, 5))
    plt.title("Sorting Algorithm Performance Comparison", fontsize=13)
    for algo in df["Algorithm"].unique():
        subset = df[df["Algorithm"] == algo]
        plt.plot(subset["Input Size"], subset["Time (s)"], marker="o", label=algo)
    plt.xlabel("Input Size")
    plt.ylabel("Execution Time (s)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def on_submit():
    try:
        problem = problem_type.get()
        size = int(input_size.get())
        data = data_order.get()
        prio = priority.get()
        recommendation = recommend_algorithm(problem, size, data, prio)
        messagebox.showinfo("Recommended Algorithm", f"✅ {recommendation}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for Input Size")

def on_show_graph():
    show_performance_graph()

root = tk.Tk()
root.title("Algorithm Recommendation System")
root.geometry("700x500")
root.configure(bg="#F5F7FA")
root.minsize(600, 450)

style = ttk.Style(root)
style.theme_use("clam")
style.configure("TLabel", background="#F5F7FA", font=("Segoe UI", 10))
style.configure("TCombobox", fieldbackground="white", background="#F0F0F0", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

title = tk.Label(root, text="Algorithm Recommendation System", font=("Segoe UI", 18, "bold"), bg="#F5F7FA", fg="#333")
title.grid(row=0, column=0, pady=10, sticky="n")

frame = tk.Frame(root, bg="white", bd=2, relief="ridge", padx=20, pady=20)
frame.grid(row=1, column=0, sticky="nsew", padx=40, pady=10)

for i in range(4):
    frame.rowconfigure(i, weight=1)
frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=2)

def on_enter(e): e.widget['background'] = '#0078D7'
def on_leave(e): e.widget['background'] = '#005A9E'

tk.Label(frame, text="Problem Type:", bg="white", font=("Segoe UI", 10, "bold")).grid(row=0, column=0, padx=10, pady=8, sticky="e")
problem_type = ttk.Combobox(frame, values=["Sorting", "Searching"])
problem_type.grid(row=0, column=1, sticky="ew")
problem_type.current(0)

tk.Label(frame, text="Input Size:", bg="white", font=("Segoe UI", 10, "bold")).grid(row=1, column=0, padx=10, pady=8, sticky="e")
input_size = tk.Entry(frame, font=("Segoe UI", 10))
input_size.grid(row=1, column=1, sticky="ew")
input_size.insert(0, "1000")

tk.Label(frame, text="Data Order:", bg="white", font=("Segoe UI", 10, "bold")).grid(row=2, column=0, padx=10, pady=8, sticky="e")
data_order = ttk.Combobox(frame, values=["Sorted", "Unsorted", "Nearly Sorted"])
data_order.grid(row=2, column=1, sticky="ew")
data_order.current(1)

tk.Label(frame, text="Priority:", bg="white", font=("Segoe UI", 10, "bold")).grid(row=3, column=0, padx=10, pady=8, sticky="e")
priority = ttk.Combobox(frame, values=["Speed", "Memory"])
priority.grid(row=3, column=1, sticky="ew")
priority.current(0)

button_frame = tk.Frame(root, bg="#F5F7FA")
button_frame.grid(row=2, column=0, pady=10)
button_frame.columnconfigure(0, weight=1)
button_frame.columnconfigure(1, weight=1)

btn = tk.Button(button_frame, text="Recommend Algorithm", command=on_submit, bg="#005A9E", fg="white",
                font=("Segoe UI", 11, "bold"), width=20, relief="flat")
btn.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

graph_btn = tk.Button(button_frame, text="Show Performance Graph", command=on_show_graph, bg="#444", fg="white",
                      font=("Segoe UI", 11, "bold"), width=20, relief="flat")
graph_btn.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
graph_btn.bind("<Enter>", lambda e: e.widget.config(bg="#333"))
graph_btn.bind("<Leave>", lambda e: e.widget.config(bg="#444"))

footer = tk.Label(root, text="Mini Project - Data Analysis of Algorithms",
                  font=("Segoe UI", 9, "italic"), fg="gray", bg="#F5F7FA")
footer.grid(row=3, column=0, pady=10, sticky="s")

root.mainloop()

