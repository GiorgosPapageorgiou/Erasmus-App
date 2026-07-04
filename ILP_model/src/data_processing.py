#any data processing function can be defined here if needed

import pandas as pd
import math
import os 

def read_students(students_file) : 
    # read an excel file
    df = pd.read_excel(students_file, sheet_name="Φύλλο1")
    # students AM
    am = df['ΑΡΙΘΜΟΣ ΜΗΤΡΩΟΥ']  
    # Filter out NaN and None elements 
    am = [item for item in am if not (isinstance(item, float) and math.isnan(item)) and item is not None]
    # students ratings
    ratings = df["Σύνολο Επίδοσης"]
    # Filter out NaN and None elements 
    ratings = [item for item in ratings if not (isinstance(item, float) and math.isnan(item)) and item is not None]
    # Filter out non-float or non-int elements 
    ratings = [item for item in ratings if isinstance(item, float) or isinstance(item, int)]
    #create a dict with am as key, and rating as value
    am_performance = dict(zip(am, ratings))  
    return df, am, am_performance

def read_universities(universities_file) :
    # read an excel file for the universities
    df2 = pd.read_excel(universities_file)
    # create a dict with universities as keys and capacities as values
    universities = df2['ΠΑΝΕΠΙΣΤΗΜΙΟ']
    capacities = df2['ΘΕΣΕΙΣ']
    uni_capacities = dict(zip(universities,capacities))
    return universities, uni_capacities

def read_pairs(pairs_file, am_performance, preferences) :
    #read an excel file for the pairs of students
    df3 = pd.read_excel(pairs_file)
    # create a dict with pair_1(1st student) as keys and pair_2(2nd student) as values
    pairs = dict(zip(df3['pair_1'], df3['pair_2']))
    #keep the lower performace of the pair
    for s1, s2 in pairs.items():
        lower_performance = min(am_performance[s1], am_performance[s2])
        #keep the preferences of the higher performance of the pair
        if lower_performance == am_performance[s1] :
            preferences[s1] = preferences[s2]
        else :
            preferences[s2] = preferences[s1]
        am_performance[s1] = lower_performance
        am_performance[s2] = lower_performance
    print(pairs)
    return pairs, am_performance

def extract_indexs(df, student, university) :
    #row index for student
    row_index = df.index[df.eq(student).any(axis=1)][0]
    #column index for university
    col_index = df.columns.get_loc(university)
    #value of the cell for SPECIFIC student and SPECIFIC university
    value_to_check = df.iloc[row_index, col_index]
    return value_to_check

def student_preferences(df, am, universities) :
    preferences = {}
    for student in am :
        preferences[student] = [None, None, None] 
        for uni in universities :
            cell_value = extract_indexs(df, student, uni)
            if cell_value == 1 :
                preferences[student][0] = uni 
            if cell_value == 2 :
                preferences[student][1] = uni
            if cell_value == 3 :
                preferences[student][2] = uni
    return preferences