#!/usr/bin/env python3

def read_input(input_file):
    with open(input_file, "r") as f:
        lines = f.read().split(',')
    return lines

def parse_limits(range):
    list = range.split('-')
    start = int(list[0])
    end = int(list[1])
    return start,end

def check_invalid(id):
    id_str = str(id)
    centrefold = int(len(id_str) / 2)
    if id_str[:centrefold] == id_str[centrefold:]:
        return True

file = 'input.txt'
ranges = read_input(file)

invalid_ids = []    # initialise list of invalid IDs


for item in ranges:
    start,end = parse_limits(item)
    series = range(start,end)
    for id in series:
        if check_invalid(id):
            invalid_ids.append(id)

answer = sum(invalid_ids)
print(f"Total sum of invalid IDs: {answer})")