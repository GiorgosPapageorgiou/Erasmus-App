#any data processing function can be defined here if needed

import pandas as pd
import math

def read_students(data_file_path) : 
    # read an excel file
    df = pd.read_excel(data_file_path, sheet_name="Φύλλο1")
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

def read_universities(data_file_path) :
    # read an excel file for the universities
    df2 = pd.read_excel(data_file_path)
    # create a dict with universities as keys and capacities as values
    universities = df2['ΠΑΝΕΠΙΣΤΗΜΙΟ']
    capacities = df2['ΘΕΣΕΙΣ']
    uni_capacities = dict(zip(universities,capacities))
    return universities, uni_capacities

def read_pairs(data_file_path) :
    #read an excel file for the pairs of students
    df3 = pd.read_excel(data_file_path)
    # create a dict with pair_1(1st student) as keys and pair_2(2nd student) as values
    pairs = dict(zip(df3['pair_1'], df3['pair_2']))
    #add an initialized extra counter for each pair, that will count the students' number 
    counter = 0
    for key in pairs :
        pairs[key] = [pairs[key], counter]
    return pairs 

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