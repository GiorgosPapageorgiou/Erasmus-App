import tkinter as tk
from tkinter import messagebox, ttk
import subprocess
import os

def run_method(script_path, text_widget, params):
    try:
        script_path = os.path.abspath(script_path)
        # Run the script and capture the output
        command = ["python", script_path] + params
        result = subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8')
        output = result.stdout
        # Display the output in the text widget
        text_widget.config(state=tk.NORMAL)
        text_widget.delete(1.0, tk.END)
        text_widget.insert(tk.END, output)
        text_widget.config(state=tk.DISABLED)
        messagebox.showinfo("Success", f"{script_path} executed successfully!")
    except subprocess.CalledProcessError as e:
        text_widget.config(state=tk.NORMAL)
        text_widget.insert(tk.END, e.stdout)
        text_widget.insert(tk.END, e.stderr)
        text_widget.config(state=tk.DISABLED)
        print(f"Error: {e.stderr}")

def validate_selections():
    if not universities_dropdown.get() or not students_dropdown.get() or not pairs_dropdown.get():
        messagebox.showerror("Error", "Please select a file for each dropdown: Students, Universities, and Pairs.")
        return False
    if (universities_dropdown.get()[-6] != students_dropdown.get()[-5]) or (pairs_dropdown.get()[-6] != students_dropdown.get()[-5]):
        messagebox.showerror("Error", "Please select matched files (e.g. 2.xls)")
        return False
    return True

def run_ILP_model():
    if not validate_selections():
        return
    params = [
        universities_dropdown.get(),
        students_dropdown.get(),
        pairs_dropdown.get()
    ]
    run_method("ILP_model/src/ILP_solver.py", output_text, params)

def run_Priority_model():
    if not validate_selections():
        return
    params = [
        universities_dropdown.get(),
        students_dropdown.get(),
        pairs_dropdown.get()
    ]
    run_method("Priority_model/src/main/python/main.py", output_text, params)

def populate_dropdown(dropdown, folder_path):
    files = os.listdir(folder_path)
    dropdown['values'] = [f for f in files if f.endswith('.xlsx') or f.endswith('.xls')]


# Create the main window
root = tk.Tk()
root.title("Assignment Methods")
root.configure(bg='#2e2e2e')

# Create buttons to choose methods
button1 = tk.Button(root, text="ILP Model", command=run_ILP_model)
button1.pack(pady=10)

button2 = tk.Button(root, text="Priority Model", command=run_Priority_model)
button2.pack(pady=10)

# Define the path to the data file
data_file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'data'))

# Define folders for dropdown menus
universities_folder = data_file_path + "\\Universities"
students_folder = data_file_path + "\\Students"
pairs_folder = data_file_path + "\\Pairs"




# Create dropdown menus for file selection
universities_frame = tk.Frame(root, bg='#2e2e2e')
universities_frame.pack(pady=10)
tk.Label(universities_frame, text="Universities", bg='#2e2e2e', fg='#dcdcdc', font=('Arial', 12)).pack(side=tk.LEFT, padx=10)
universities_dropdown = ttk.Combobox(universities_frame, state="readonly")
universities_dropdown.pack(side=tk.LEFT, padx=10)
populate_dropdown(universities_dropdown, universities_folder)

students_frame = tk.Frame(root, bg='#2e2e2e')
students_frame.pack(pady=10)
tk.Label(students_frame, text="Students", bg='#2e2e2e', fg='#dcdcdc', font=('Arial', 12)).pack(side=tk.LEFT, padx=10)
students_dropdown = ttk.Combobox(students_frame, state="readonly")
students_dropdown.pack(side=tk.LEFT, padx=10)
populate_dropdown(students_dropdown, students_folder)

pairs_frame = tk.Frame(root, bg='#2e2e2e')
pairs_frame.pack(pady=10)
tk.Label(pairs_frame, text="Pairs", bg='#2e2e2e', fg='#dcdcdc', font=('Arial', 12)).pack(side=tk.LEFT, padx=10)
pairs_dropdown = ttk.Combobox(pairs_frame, state="readonly")
pairs_dropdown.pack(side=tk.LEFT, padx=10)
populate_dropdown(pairs_dropdown, pairs_folder)

# Create a text widget to display the output
output_text = tk.Text(root, wrap=tk.WORD, state=tk.DISABLED, width=100, height=30, bg='#1e1e1e', fg='#dcdcdc', insertbackground='#dcdcdc', font=('Arial', 12))
output_text.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()
