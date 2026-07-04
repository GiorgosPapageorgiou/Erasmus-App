import pandas as pd
import math


#the whole app in a script


# read an excel file
df = pd.read_excel('dataset_modified.xls', sheet_name="Φύλλο1")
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


# read an excel file for the universities
df2 = pd.read_excel('universities.xlsx')
# create a dict with universities as keys and capacities as values
universities = df2['ΠΑΝΕΠΙΣΤΗΜΙΟ']
capacities = df2['ΘΕΣΕΙΣ']
uni_capacities = dict(zip(universities,capacities))

#read an excel file for the pairs of students
df3 = pd.read_excel('pairs.xlsx')
# create a dict with pair_1(1st student) as keys and pair_2(2nd student) as values
pairs = dict(zip(df3['pair_1'], df3['pair_2']))
#add an initialized extra counter for each pair, that will count the students' number 
counter = 0
for key in pairs :
    pairs[key] = [pairs[key], counter]




#create a dict for the final assignments 
final_assignments = {}

# the algorithm for assigning students to universities,
#find the value of the cell for each student in row, and each university in column
i=0
while i < len(am):

    #create a dict of potential assignments for each student, and keep the highest preference at the end
    potential_assign = {}

    #initiate flag for pairs
    flag_pairs = False
    #check if the student has a pair
    for key in pairs :
        if am[i] == key or am[i] == pairs[key][0] :
            pairs[key][1] += 1
            flag_pairs = True
            break
    
    #execute the algorithm when student hasn't pair or is the second in the pair
    if flag_pairs == False or (flag_pairs == True and pairs[key][1] == 2) :   

        #row index for student
        row_index = df.index[df.eq(am[i]).any(axis=1)][0]
        j= 0
        while j < len(universities) :
            #column index for university
            col_index = df.columns.get_loc(universities[j])
            #value of the cell for SPECIFIC student and SPECIFIC university
            value_to_check = df.iloc[row_index, col_index]
            if value_to_check != None :
                #start with 1st preference
                preference = 1
                flag = True
                while flag and preference <= 3 : 
                    if value_to_check == preference :
                        #check the capacity of the university, when we have pair or student
                        if flag_pairs :
                            if uni_capacities[universities[j]] > 1 :
                                flag = False
                                #add universities to the potential dict
                                potential_assign[preference] = universities[j] 
                        else :
                            if uni_capacities[universities[j]] > 0 :
                                flag = False
                                #add universities to the potential dict
                                potential_assign[preference] = universities[j] 
                    #move on the next preference
                    preference += 1        
            #next university
            j += 1
        #check if the potential_assing dict is empty, and then choose the highest preference
        if len(potential_assign) != 0 :
            highest_preference = min(potential_assign)
            #assign finally the student or the pair to the highest preference
            if flag_pairs :
                final_assignments[pairs[key][0]] = (am_performance[pairs[key][0]], highest_preference, potential_assign[highest_preference], "pairsss ")
                final_assignments[key] = (am_performance[key], highest_preference, potential_assign[highest_preference], "pairsss ")
                print( pairs[key][0], "  :  ", final_assignments[pairs[key][0]], flag_pairs)
                print( key, "  :  ", final_assignments[key], flag_pairs)
            else :
                final_assignments[am[i]] = (am_performance[am[i]], highest_preference, potential_assign[highest_preference])
                print( am[i], "  :  ", final_assignments[am[i]], flag_pairs)
                
            
            #decrease the capacity of the university
            uni_capacities[potential_assign[highest_preference]] -= 1
        else :
            #no assignment for some students or pairs
            if flag_pairs :
                final_assignments[pairs[key][0]] = (am_performance[pairs[key][0]], None, "pairssss ")
                final_assignments[key] = (am_performance[key], None, "pairssss ")
            else :
                final_assignments[am[i]] = (am_performance[am[i]], None)   
    #next student
    i += 1

#print the final assignments
for key, value in final_assignments.items() :
    print(int(key), " : ", value)


    


    