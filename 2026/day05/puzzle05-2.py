import math

path = '2026/day05/input.txt'

with open(path) as file:
    data = file.read().replace('\n', '').split(' ')

print(data)


# functions

def layer(entry: int, instructionList, depth):

    output = 0

    depth -= 1

    if entry < 10000 and depth > 0:

        for instruction in instructionList:
            entryTemp = compute(entry, instruction)
            layerTemp = layer(entryTemp, instructionList, depth)

            if layerTemp == -1:

                output += entryTemp

            else:
                output += layerTemp

    else:
        output = -1
    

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



# processing

entry = 0

entry = layer(entry, instructionList=data, depth=6)

print(f'Solution: {entry}')



entrySet = {0}
solutionSet = set()
delta = -1

while delta != 0:

    length1 = len(entrySet)

    entrySetTemp = set()
    entrySetDiscard = set()

    print(len(entrySet))
    #print(entrySet)

    for entry in entrySet:

        for instruction in data:

            temp = compute(entry, instruction=instruction)

            if temp >= 10000:
                solutionSet.add(entry)
                entrySetDiscard.add(entry)

            else:
                entrySetTemp.add(temp)
                entrySetDiscard.add(entry)

    #print(entrySetDiscard)
    entrySet.discard(0)
    entrySet.difference_update(entrySetDiscard)
    entrySet.update(entrySetTemp)

    length2 = len(entrySet)
    delta = length2 - length1

solutionSet.update(entrySet)

solution = 0

for i in solutionSet:
    solution += i

print(f'Solution: {solution}')






# two idead:
# first: implement like 05-1 and just use recursion, sort for duplicates in set later
# second: start with set and therefore regulate duplicates, doesn't necessarily require recursion
# not 41263445, too low
