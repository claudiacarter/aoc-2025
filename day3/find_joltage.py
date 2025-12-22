#!/usr/bin/env python3
import numpy as np

# test_data_banks = [
# "234234234234278",
# "818181911112111",
# "811111111111119",
# "987654321111111"]

def parse_file(filename: str):
    with open(filename) as file:
        lines = file.readlines()
        banks_str = [line.strip() for line in lines]
    return banks_str

def get_first_digit_idx(bank_int: list[int]) -> int:
    bank_sliced = bank_int[:-1]
    idx_max = np.argmax(bank_sliced)
    return idx_max

def get_second_digit_idx(bank_int: list[int], idx_first: int) -> int:
    bank_remainer = bank_int[idx_first+1:]
    idx_max_remainer = np.argmax(bank_remainer)
    idx_max = idx_first + (idx_max_remainer + 1)
    return idx_max

def get_next_digit_idx(bank_int: list[int], idx_prev: int, batteries_remaining: int) -> int:
    if -batteries_remaining+1 >= 0:
        bank_remainer = bank_int[idx_prev+1:]
    else:
        bank_remainer = bank_int[idx_prev+1:-batteries_remaining+1]
    # print(bank_remainer)    
    idx_max_remainer = np.argmax(bank_remainer)
    idx_max = idx_prev + (idx_max_remainer + 1)
    return idx_max

def make_joltage_from_digits(digits: list[int]) -> int:
    joltage_str = str(digits[0])
    for digit in digits[1:]:
        joltage_str += str(digit)
    joltage = int(joltage_str)
    return joltage

banks_str = parse_file("input.txt")
#banks_str = test_data_banks

joltage_sum = 0
for bank_str in banks_str:
    bank_int: list[int] = [int(char) for char in bank_str]
    idx_first = get_first_digit_idx(bank_int)
    idx_second = get_second_digit_idx(bank_int, idx_first)
    idxs = [idx_first, idx_second]
    digits = []
    for i in idxs:
        digits.append(bank_str[i])
    joltage = make_joltage_from_digits(digits)
    joltage_sum += joltage

print(f"Batteries on: 2, Joltage sum: {joltage_sum}")
num_batteries=12
#num_batteries = 2 (not (yet?) working when num_batteries is 2)
joltage_sum = 0

for bank_str in banks_str:
    # create a list of integers representing the bank
    bank_int: list[int] = [int(char) for char in bank_str]

    # Get the indexes of the digits that will contirbute towards the joltage
    idx_first = get_next_digit_idx(bank_int = bank_int, 
                                   idx_prev = -1, 
                                   batteries_remaining = 12)

    idxs = [idx_first]
    for n in range(1,num_batteries):
        if idxs[-1] == len(bank_int)-2:
            idxs.append(len(bank_int)-1)
        else:
            next_idx = get_next_digit_idx(bank_int=bank_int, 
                                        idx_prev=idxs[-1],
                                        batteries_remaining=num_batteries-n)
            idxs.append(next_idx)

    digits = []
    for i in idxs:
        digits.append(bank_str[i])

    joltage = make_joltage_from_digits(digits)
    joltage_sum += joltage
    print(joltage)

print(f"Batteries on: {num_batteries}, Joltage sum: {joltage_sum}")


