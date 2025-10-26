import re

with open("input.txt", "r") as file:
    memory = file.read()

# Part 1
pattern = r'mul\((\d{1,3}),(\d{1,3})\)'

mul_instructions = re.findall(pattern, memory)

total = sum(int(x) * int(y) for x, y in mul_instructions)

print(f"Part 1 Total: {total}")

# Part 2
mul_pattern = r'mul\(\d{1,3},\d{1,3}\)'
do_pattern = r'do\(\)'
dont_pattern = r"don't\(\)"
token_pattern = f'{mul_pattern}|{do_pattern}|{dont_pattern}'
tokens = re.findall(token_pattern, memory)

total = 0
mul_enabled = True  

for token in tokens:
    if token == "do()":
        mul_enabled = True
    elif token == "don't()":
        mul_enabled = False
    else:  
        if mul_enabled:
            mul_instruction = re.findall(r'\d+', token)
            x, y = int(mul_instruction[0]), int(mul_instruction[1])
            total += x * y

print(f"Part 2 Total: {total}")