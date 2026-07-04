#Any assignment functions can be defined here if needed

import data_processing

def final_assignment(potential_assign, flag_pairs, final_assignments, pairs, key, student_alone, am_performance, uni_capacities) :
    #check if the potential_assign dict is empty, and then choose the highest preference
    if len(potential_assign) != 0 :
        highest_preference = min(potential_assign)
        #assign finally the student or the pair to the highest preference
        if flag_pairs :
            student_1 = key
            student_2 = pairs[key][0]
            final_assignments[student_1] = (am_performance[student_1], highest_preference + 1, potential_assign[highest_preference], "pairs ")
            final_assignments[student_2] = (am_performance[student_2], highest_preference + 1, potential_assign[highest_preference], "pairs ")  
        else :
            final_assignments[student_alone] = (am_performance[student_alone], highest_preference + 1, potential_assign[highest_preference])
        #decrease the capacity of the university
        uni_capacities[potential_assign[highest_preference]] -= 1
    else :
        #no assignment for some students or pairs
        if flag_pairs :
            student_1 = key
            student_2 = pairs[key][0]
            final_assignments[student_1] = (am_performance[student_1], None, "pairs ")
            final_assignments[student_2] = (am_performance[student_2], None, "pairs ")
        else :
            final_assignments[student_alone] = (am_performance[student_alone], None)

    return final_assignments, uni_capacities


def create_potential_assignments(df, student, university, preference, flag_pairs, uni_capacities, potential_assign):
    #They are None values in preferences dict
    if university != None :
        #check the capacity of the university, when we have pair or student
        if flag_pairs :
            if uni_capacities[university] > 1 :
                #add universities to the potential dict
                potential_assign[preference] = university 
        else :
            if uni_capacities[university] > 0 :
                #add universities to the potential dict
                potential_assign[preference] = university 
    return potential_assign
