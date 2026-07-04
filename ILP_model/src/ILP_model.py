import pyomo.environ as pyo
import data_processing


def ILP_model(universities_file, students_file, pairs_file) :
    # read students data
    df, am, am_performance = data_processing.read_students(students_file)
    # read universities data
    universities, uni_capacities = data_processing.read_universities(universities_file)
    # gather the students' preferences
    preferences = data_processing.student_preferences(df, am, universities)
    # read pairs data
    pairs, am_performance = data_processing.read_pairs(pairs_file, am_performance, preferences)
    

    # Create a model
    model = pyo.ConcreteModel()

    # Indices for students and universities
    model.S = pyo.Set(initialize=am)
    model.U = pyo.Set(initialize=universities)

    # Decision variables: x[s, u] = 1 if student s is assigned to university u
    model.x = pyo.Var(model.S, model.U, domain=pyo.Binary)

    # Objective: Maximize total weighted preference score, student s - university u
    def obj_expression(model):
        # Objective : ( 0.1 * performance_of_student ) * ( 3 - university_position_in_student's_preference ) 
        return sum(model.x[s, u] * ((3 - preferences[s].index(u)) if u in preferences[s] else 0) * am_performance[s] * 0.5 for s in model.S for u in model.U)
    model.objective = pyo.Objective(rule=obj_expression, sense=pyo.maximize)

    # Constraint: Each student is assigned to 0 or 1 university
    def one_uni_per_student(model, s):
        return sum(model.x[s, u] for u in model.U) <= 1
    model.one_uni_per_student = pyo.Constraint(model.S, rule=one_uni_per_student)

    # Constraint: University capacity
    def uni_capacity(model, u):
        return sum(model.x[s, u] for s in model.S) <= uni_capacities[u]
    model.uni_capacity = pyo.Constraint(model.U, rule=uni_capacity)

    # Constraint: Student pairs
    model.pair_constraints = pyo.ConstraintList()
    for u in model.U:
        for s1, s2 in pairs.items():
            model.pair_constraints.add(model.x[s1, u] == model.x[s2, u])

    return model, preferences