#!/usr/bin/env python3
import re

def read_input(input_file):
    with open(input_file, "r") as f:
        lines = f.read().split(',')
    return lines

def parse_limits(range:str):
    limits_list = range.split('-')
    start = int(limits_list[0])
    end = int(limits_list[1])
    return start,end

def check_invalid_part_1(id:str):
    # in part 1 IDs are invalid when they contain ONLY of two repeats (e.g. 1212, 123567123567 would both be invalid)
    id_str = str(id)
    centrefold = int(len(id_str) / 2)
    if id_str[:centrefold] == id_str[centrefold:]:
        return True
    
def check_invalid_part_2(id:str):
    # in part 2 this is extended to any number of repeats, e.g. 158158158 is invalid whereas in part 1 it would have been valid
    id_str = str(id)
    id_len = len(id_str)

    # find possible repeat sizes and add to list
    list_sizes = []
    for repeat_size in range(1, id_len // 2 + 1):
        if id_len % repeat_size == 0:
            list_sizes.append(repeat_size)

    #loop through each and check if first <repeat_size> digits are found again the right number of times to equal id len
    for repeat_size in list_sizes:
        repeat_unit = id_str[:repeat_size]
        num_repeats = len(re.findall(repeat_unit,id_str))
        total_len_repeats = num_repeats * repeat_size
        if total_len_repeats == len(id_str):
            return True

file = 'input.txt'
ranges = read_input(file)

invalid_ids_part_1 = []    # initialise list of invalid IDs
invalid_ids_part_2 = []


for item in ranges:
    start,end = parse_limits(item)
    series = range(start,end + 1)
    for id in series:
        if check_invalid_part_1(id):
            invalid_ids_part_1.append(id)
        if check_invalid_part_2(id):
            invalid_ids_part_2.append(id)

# PART ONE
answer_part_1 = sum(invalid_ids_part_1)
print(f"Part 1 total sum of invalid IDs: {answer_part_1}")

# PART TWO
answer_part_2 = sum(invalid_ids_part_2)
print(f"Part 2 total sum of invalid IDs: {answer_part_2}")