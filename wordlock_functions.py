"""CSC108: Fall 2024 -- Assignment 1: Wordlock

This code is provided solely for the personal and private use of students 
taking the CSC108 course at the University of Toronto. Copying for purposes 
other than this use is expressly prohibited. All forms of distribution of 
this code, whether as given or with any changes, are expressly prohibited.

All of the files in this directory and all subdirectories are:
Copyright (c) 2024 CSC108 Teaching Team
"""

# Move constants
ROTATE = 'R'
SWAP = 'S'
CHECK = 'C'

# Constant for hint functions
HINT_MODE_SECTION_LENGTH = 3


def get_section_start(section_num: int, section_len: int) -> int:
    """Return the starting index of the section corresponding to section_num
    if the length of a section is section_len.

    >>> get_section_start(1, 3)
    0
    >>> get_section_start(2, 3)
    3
    >>> get_section_start(3, 3)
    6
    >>> get_section_start(4, 3)
    9
    """
    # write your code for get_section_start here
    return (section_num-1) * section_len


#write the rest of your functions here 
def is_valid_move (valid_move:str)->bool:
    """Return True if and only if the valid_move represents a valid move i.e., 
    it matches one of the three move constants: ROTARE; SWAP; CHECK.
    
    >>> is_valid_move(ROTATE)
    True
    >>> is_valid_move(SWAP)
    True
    >>> is_valid_move(CHECK)
    True
    >>> is_valid_move('move')
    False
    """
    if valid_move == ROTATE:
        return True
    elif valid_move == SWAP:
        return True
    elif valid_move == CHECK:
        return True
    else:
        return False
    
def get_num_sections(answer_str:str, ans_sec_len:int) -> int:
    """Return the number of sections in the answer_str, 
    based on the values of the ans_sec_len that is the section length, 
    and length of answer_str.
    
     >>> get_num_sections('HARDEN', 3)
     2
     >>> get_num_sections('FLOWER', 2)
     3
     >>> get_num_sections('GREATDAY', 2)
     4
     """
    nume_of_section = len(answer_str)
    return nume_of_section // ans_sec_len

def is_valid_section(va_sec_num:int, va_anstr:str,va_slen:int)-> bool:
    """Return True if and only if the valid_sec_num represents a section number, 
    that is valid which are 1 or 2 or 3 or 4 for the given answer string: 
    valid_anstr and section length: valid_slen.
    
    >>> is_valid_section(1 , 'copy', 2)
    TRUE
    >>> is_valid_section(2 , 'harden', 3)
    TRUE
    >>> is_valid_section(4 , 'harden', 3)
    False
    """
    
    if va_sec_num <= (len(va_anstr) // va_slen) and (len(va_anstr)%va_slen==0):
        return True
    else:
        return False

def check_section(game_state:str, che_answer: 
                  str, che_secnum:int, che_seclen:int) -> bool:
    """Return True if and only if the specified section in the 
    game_state matches the same section in the check_answer.
    
    >>> check_section('checkturth', 'checktruth', 1 , 5)
    True
    >>> check_section('checkturth', 'checktruth', 2 , 5)
    False
    """
    
    if game_state[get_section_start(che_secnum,che_seclen):
    (che_secnum*che_seclen-1)+1] == che_answer[get_section_start
    (che_secnum,che_seclen):(che_secnum*che_seclen-1)+1] :
        return True
    else:
        return False
    
def modify_section (mod_gstate:str,mod_move: str,mod_secnum: 
                    int,mod_seclen: int) -> str:
    """Return a new string that reflects the updated game state called 
    mod_gstate after applying the given mod_move to the specified mod_secnum 
    section if the length of the section is mod_seclen.
    
    <<< modify_section('teerkocrlkae', 'S', 2 , 4)
    'teerrocklkae' 
    <<< modify_section('teerkocrlkae', 'R', 2 , 4)
    'teerrkoclkae'
    """
    
    first = mod_gstate[get_section_start(mod_secnum,mod_seclen)]
    last = mod_gstate[(mod_secnum*mod_seclen-1)]    
    
    if mod_move == SWAP:
        
        s_point = (mod_secnum-1)*mod_seclen
        e_point = mod_secnum*mod_seclen-1
        
        mod_gstate= mod_gstate[0:(s_point)] + last + mod_gstate[(s_point)+1: 
        (e_point)] + first + mod_gstate[((e_point)+1):]
        # To swap the first and last letter within the specific section 
        
        return mod_gstate
    elif mod_move == ROTATE:
        
        s_point2 = (mod_secnum-1)*mod_seclen
        e_point2 = mod_secnum*mod_seclen-1  
        
        mod_gstate= mod_gstate[0: 
        (s_point2)] + last + first + mod_gstate[(s_point2)+1: 
        (e_point2)]  + mod_gstate[(e_point2+1):]
        
        return mod_gstate
    else: 
        return None
    
def section_needs_swap (need_gstate: str,need_ans: str, need_va_secnum: 
                        int) -> bool:
    """Return True if and only if the specified section,need_va_secnum, in the 
    need_gstate will never match the same section in the need_ans string, 
    without doing a Swap move.Oherwise, it will return false.
    
    <<< section_needs_swap('HERCTA', 'HERCAT', 2)
    True
    <<< section_needs_swap('HISCTA', 'HISACT', 2)
    False
    """
    start= get_section_start(need_va_secnum, HINT_MODE_SECTION_LENGTH)
    end= need_va_secnum * HINT_MODE_SECTION_LENGTH - 1
    
    if need_gstate[start: end+1]== need_ans[start: end+1]:
        return False
    elif need_ans[start: end]== need_gstate[end] + need_gstate[start]:
        return False
    elif need_ans[start + 1: end + 1]== need_gstate[end] + need_gstate[start]:
        return False 
    else:
        return True

def get_move_hint(h_gstate: str, h_ans: str, h_secnum: int) -> str:
    """Return a move that will help the player rearrange the specified 
    h_secnum section correctly (either ROTATE or SWAP) by comparing 
    the same section,h_secnum, of h_gstate (game state) and,
    h_ans(answer).
    
    <<< get_move_hint('HERCTA', 'HERCAT', 2)
    'S'
    <<< get_move_hint('HISCTA', 'HISACT', 2)
    'R'
    """
    h_start= (h_secnum-1)* HINT_MODE_SECTION_LENGTH
    h_end= (h_secnum * HINT_MODE_SECTION_LENGTH) - 1  
        
    if section_needs_swap(h_gstate, h_ans, h_secnum) :
        return SWAP
    else:
        if h_gstate[h_start: h_end+1]== h_ans[h_start: h_end+1]:
            return "This section has already matched"
        else: 
            return ROTATE        
            
        
        
        
    
    
    
    
    
    

    
    
    
        

    
    
    
    



    



    
    
        
    
    
    
    
    
    
    
    
    
    
    
