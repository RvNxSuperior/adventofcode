import math

path = '2026/day04/input.txt'

with open(path) as file:
    data = file.read().splitlines()

colors = ['r', 'o', 'y', 'g', 'b', 'v']

solution = 0
count = 0

for code in data:

    count += 1
    length = len(code)
    positions = dict()
    colorsTemp = []

    for i in range(length):

        if code[i] in colors:

            positions.update({i: code[i]})

            if code[i] not in colorsTemp:

                colorsTemp.append(code[i])

    if len(colorsTemp) <= 1:

        solution += 1
        print(f'{count}: {code} - 1')

    else:

        for possibleSolution in range(len(colorsTemp), length):

            viable = True

            instructions = '?' * possibleSolution

            for pos in positions:

                tempPos = pos % possibleSolution

                if instructions[tempPos] == '?':

                    instructions = instructions[:tempPos] + positions[pos] + instructions[tempPos+1:]

                    #print(instructions)

                elif instructions[tempPos] == positions[pos]:

                    pass

                else:

                    viable = False

            if viable == True:

                solution += possibleSolution
                print(f'{count}: {code} - {possibleSolution}')
                #print((instructions * math.ceil(length/possibleSolution))[:length])
                break

        if viable == False:

            solution += length


            




print(f'Solution: {solution}')
print(f'Code count: {len(data)}')
print(f'Average instructions per code: {round(solution/len(data), 2)}')



# idea: iterate through possible solutions, then create temporary instructions and iterate through the code using the possible solution as mod
# not 6714, too low
# not 7338, too low
# not 7941

