path = '2026/day04/input.txt'

with open(path) as file:
    data = file.read().splitlines()

colors = ['r', 'o', 'y', 'g', 'b', 'v']

count = 0

for code in data:

    length = len(code)
    positions = dict()
    colorsTemp = []

    for i in range(length):

        if code[i] in colors:

            positions.update({i: code[i]})

            if code[i] not in colorsTemp:

                colorsTemp.append(code[i])

    if len(colorsTemp) <= 1:

        count += 1

    else:

        for possibleSolution in range(len(colorsTemp), length):

            posTemp = []

            



print(f'Solution: {count}')