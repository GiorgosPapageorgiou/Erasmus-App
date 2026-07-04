import tkinter as tk
from tkinter import messagebox
import subprocess
import os 

def run_method(script_path, text_widget):
    
    try :
        script_path = os.path.abspath(script_path)
        # Run the script and capture the output
        result = subprocess.run(["python", script_path], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8')
        output = result.stdout
        # Display the output in the text widget
        text_widget.config(state=tk.NORMAL)  # Make the text widget editable
        text_widget.delete(1.0, tk.END)  # Clear previous output
        text_widget.insert(tk.END, output)  # Insert new output
        text_widget.config(state=tk.DISABLED)  # Make the text widget read-only
        messagebox.showinfo("Success", f"{script_path} executed successfully!")
    except subprocess.CalledProcessError as e:
        output_text.insert(tk.END, e.stdout)
        output_text.insert(tk.END, e.stderr)
        print(f"Error: {e.stderr}")

def run_ILP_model():
    run_method("ILP_model/src/ILP_solver.py", output_text)
def run_Priority_model():
    run_method("Priority_model/src/main/python/main.py", output_text)

# Create the main window
root = tk.Tk()
root.title("Assignment Methods")

# Apply dark grey mode
root.configure(bg='#2e2e2e')

# Create buttons to choose methods
button1 = tk.Button(root, text="ILP Model", command=run_ILP_model)
button1.pack(pady=10)

button2 = tk.Button(root, text="Priority Model", command=run_Priority_model)
button2.pack(pady=10)

# Create a text widget to display the output
output_text = tk.Text(root, wrap=tk.WORD, state=tk.DISABLED, width=100, height=30, bg='#1e1e1e', fg='#dcdcdc', insertbackground='#dcdcdc', font=('Arial', 12))
output_text.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()

