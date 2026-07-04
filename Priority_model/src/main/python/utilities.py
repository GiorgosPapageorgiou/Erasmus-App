# Any utility functions can be defined here if needed

import math
import data_processing

#check if the student has a pair
def check_pair(pairs, student):
    flag = False
    for key in pairs :
        if student == key or student == pairs[key][0] :
            pairs[key][1] += 1
            flag = True
            break
    return flag, key

#condition for continueing the algorithm when the student hasn't pair, or student is the second in the pair
def continue_assignments(flag_pairs, pairs, key) :
    flag = flag_pairs == False or (flag_pairs == True and pairs[key][1] == 2)
    return flag





