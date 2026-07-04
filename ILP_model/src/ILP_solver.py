import pyomo.environ as pyo
import ILP_model
import sys
import os 

# Ensure UTF-8 encoding for stdout
sys.stdout.reconfigure(encoding='utf-8')

def ILP_solver(universities_file, students_file, pairs_file):

    model, preferences = ILP_model.ILP_model(universities_file, students_file, pairs_file)
    # Solver
    solver = pyo.SolverFactory('glpk')
    result = solver.solve(model, tee=False)  # tee=True for solver output

    # Display results
    if result.solver.status == pyo.SolverStatus.ok and result.solver.termination_condition == pyo.TerminationCondition.optimal:
        for s in model.S:
            flag = True
            # cut from 82xxxx.0, the .0
            s = int(s)
            for u in model.U:
                if pyo.value(model.x[s, u]) == 1:
                    #preference from 0-1-2 to 1-2-3
                    pref = preferences[s].index(u) + 1
                    print(f"{s} is assigned to {u}.   Preference: {pref}.")
                    flag = False
            #check if a student is not assigned
            if flag :
                print(f"{s} is not assigned to a university...")
        print("-------------------------------------------")
        print(f"Optimal solution :  {pyo.value(model.objective)}")
        print("-------------------------------------------")

    else:
        print("No optimal solution found or an error occurred.")

if __name__ == "__main__":
    universities_file = sys.argv[1]
    universities_file = os.path.abspath(os.path.join(os.path.dirname(__file__), f'../../data/Universities/{universities_file}'))
    students_file = sys.argv[2]
    students_file = os.path.abspath(os.path.join(os.path.dirname(__file__), f'../../data/Students/{students_file}'))
    pairs_file = sys.argv[3]
    pairs_file = os.path.abspath(os.path.join(os.path.dirname(__file__), f'../../data/Pairs/{pairs_file}'))
    ILP_solver(universities_file, students_file, pairs_file)
