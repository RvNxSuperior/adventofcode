import math

path = '2026/day05/input.txt'

with open(path) as file:
    data = file.read().replace('\n', '').split(' ')

print(data)


# functions

def layer(entry: list, instructionList, depth):

    output = [entry]

    depth -= 1

    if depth >= 0:

        for i in instructionList:
            entryTemp = entry.copy()
            entryTemp.append(i)
            output.extend(layer(entryTemp, instructionList, depth))

    

    return output


def compute(num, instruction: str):

    instruction = instruction.replace('[', '')
    instruction = instruction.replace(']', '')

    if '*' in instruction:

        num = num * int(instruction[1:])

    elif '/' in instruction:

        num = math.floor(num/int(instruction[1:]))

    elif '->' in instruction:

        temp = instruction.split('->')

        num = int(str(num).replace(temp[0], temp[1]))

    elif 'bksp' in instruction:

        if len(str(num)) > 1:

            num = int(str(num)[:-1])

        else:

            num = 0

    elif 'oct' in instruction:

        num = int(oct(num)[2:])

    else:

        num = int(str(num) + instruction)  



    return num






# preprocessing
# finding all possible solutions up until 3 deep

solutionList = []

solutionList = layer(entry=solutionList, instructionList=data, depth=3)


# processing

solutionSet = set()
solution = 0

for i in solutionList:

    num = 0

    for inst in i:

        num = compute(num, inst)

    solutionSet.add(num)


for entry in solutionSet:

    solution += entry


print(f'Solution: {solution}')


# not 30987, too high