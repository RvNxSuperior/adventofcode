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






# preprocessing
# finding all possible solutions up until 3 deep

solutionList = []

solutionList = layer(entry=solutionList, instructionList=data, depth=3)

print(len(solutionList))