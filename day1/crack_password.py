#!/usr/bin/env python3

import numpy as np

def read_input(f):
    with open(f, "r") as file:
        text=file.read()
        return text.splitlines()

input_file = 'input.txt'
instructions = read_input(input_file)

starting_point = 50
current_point = starting_point
counter = 0

for instruction in instructions:
    number = int(instruction[1:])
    if abs(number) > 100:
        full_turns = np.floor(number / 100)
        counter += full_turns
        number = number % 100

    if instruction.startswith('L'):
        number *= -1
    if instruction.startswith('R'):
        number *= 1
        
    prev_point = current_point
    current_point += number

    if current_point > 99:
        current_point -= 100
        counter += 1
    elif current_point < 0:
        current_point +=100
        if prev_point != 0:
            counter += 1
    elif current_point == 0:
        counter += 1

print(f"Password is {int(counter)}")



