path = '2026/day05/input.txt'

with open(path) as file:
    data = file.read().replace('\n', '').split(' ')

print(data)


# functions

def layer(inputList, instructionList, depth):

    output = []

    output.append(inputList)

    for item in instructionList:

        output.append(inputList.append(item))

    layer += 1

    return output, layer






# preprocessing
# finding all possible solutions up until 3 deep

depth = 0

