import pandas as pd
import math
import data_processing
import assignments
import utilities
import sys
import os

def main(universities_file, students_file, pairs_file) :

    # Ensure UTF-8 encoding for stdout
    sys.stdout.reconfigure(encoding='utf-8')
    
    #read students data
    df, am, am_performance = data_processing.read_students(students_file)
    #read universities data
    universities, uni_capacities = data_processing.read_universities(universities_file)
    #read pairs data
    pairs = data_processing.read_pairs(pairs_file)


    #create a dict for the final assignments 
    final_assignments = {}
    #gather the students' preferences
    preferences = data_processing.student_preferences(df, am, universities)
    #iterate each student
    i=0
    while i < len(am):
        #initiate flag for pairs
        flag_pairs = False
        #check if the student has a pair
        flag_pairs, key = utilities.check_pair(pairs, am[i])
        #execute the assignment algorithm WHEN student hasn't pair or is the second in the pair
        if utilities.continue_assignments(flag_pairs, pairs, key) :
            #create a potential assignment dict for each student
            potential_assign = {}  
            j= 0
            #iterate unis based on student preference, for creating the dict
            while j < len(preferences[am[i]]) :
                potential_assign = assignments.create_potential_assignments(df, am[i], preferences[am[i]][j], j, flag_pairs, uni_capacities, potential_assign)      
                #next selected university
                j += 1
            #assign or not student/pairs to uni, based on potential assignments
            final_assignments, uni_capacities = assignments.final_assignment(potential_assign, flag_pairs, final_assignments, pairs, key, am[i], am_performance, uni_capacities)    
        #next student
        i += 1

    count = 0
    #print the final assignments and count the metric for the comparison with ILP model
    for key, value in final_assignments.items() :
        print(int(key), " : ", value)
        if value[1] != None :
            count = count + am_performance[key] * (4 - value[1]) * 0.5
    print("-------------------------------------------")
    print(f"Optimal solution :  {count}")
    print(students_file)
    print("-------------------------------------------")



if __name__ == "__main__":

    # Check if arguments are provided
    if len(sys.argv) == 4 :
        universities_file = sys.argv[1]
        universities_file = os.path.abspath(os.path.join(os.path.dirname(__file__), f'../../../../data/Universities/{universities_file}'))
        students_file = sys.argv[2]
        students_file = os.path.abspath(os.path.join(os.path.dirname(__file__), f'../../../../data/Students/{students_file}'))
        pairs_file = sys.argv[3]
        pairs_file = os.path.abspath(os.path.join(os.path.dirname(__file__), f'../../../../data/Pairs/{pairs_file}'))
    else:
        data_file_path1 = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../data/dataset_modified.xls'))
        students_file = data_file_path1
        data_file_path2 = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../data/universities.xlsx'))
        universities_file = data_file_path2
        data_file_path3 = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../data/pairs.xlsx'))
        pairs_file = data_file_path3
        print("222222222")

    main(universities_file, students_file, pairs_file)
