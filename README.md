# Erasmus App

This is a Python project for assigning Erasmus students to universities based on their performance and preferences.

---

## **Priority Model**

- **File**: `app.py` (before modularization)
- **How to Run**:
  1. Install the `pandas` library if you haven't already:
     ```bash
     pip install pandas
     ```
  2. Navigate to the directory `Priority_model/src/main/python` and run:
     ```bash
     python main.py
     ```

---

## **ILP Model**

- **Requirements**:
  1. `pyomo` library
  2. `glpk` Solver

- **How to Run**:
  1. Navigate to the directory `Priority_model/src` and run:
     ```bash
     python ILP_solver.py
     ```

---

## **Comparison of Models**

Compare the solutions of the two models based on the following metric:

Metric = Σ (0.1 * performance_of_student) * (3 -  university_position_in_student's_preference)

**Example**:  
Metric = [0.1 * 7.25] * [3 - 2] = 0.725

(for a student with a performance score of 7.25 assigned to their 2nd university preference)


for number 1 data:
- Priority model metric : **81.3**
- ILP model metric : **91.52**


---

## **User Interface (UI) and final Usage**

I created a Python script (`new_main_ui.py`) where you can select which model to apply and on which files. There are three file categories:

1. **Students**: Excel files containing student data
2. **Universities**: Excel files containing university data
3. **Pairs**: Excel files containing data about student-university assignments

After selecting the files and the model you want, the assignments are displayed along with the optimal solution metric for the chosen model.

**How to Run**:
  1. Navigate to the root of the project:
     ```bash
     python new_main_ui.py

---

## **Excel Files**

Excel files must follow specific formatting to be readable by the application. Templates are provided for each category. Open the templates, input the new data, and save the Excel files as new files.
