import math

path = '2026/day04/input.txt'

with open(path) as file:
    data = file.read()

data = [data.replace('\n', '')]


colors = ['r', 'o', 'y', 'g', 'b', 'v']


# functions

def check(code, solution):

    for pos in range(len(code)):

        if code[pos] != '?' and code[pos] != solution[pos%len(solution)]:

            return False

    return True


def stat(solution):

    if solution in solutionDict:

        solutionDict[solution] += 1

    else:
        solutionDict.update({solution:1})


solutionList = [] #2d list of index, code, solution-code and solution
solutionDict = dict() #sum of how often a solution is given


# processing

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
        #print(f'{count}: {code} - 1')

        stat(solution=1)

        if len(colorsTemp) == 1:
            solutionList.append([count, code, colorsTemp[0], 1])

        else:
            solutionList.append([count, code, 'r', 1])

    else:

        for possibleSolution in range(len(colorsTemp), length+1):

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
                #print(f'{count}: {code} - {possibleSolution} - ', end='')
                checkSol = check(code, instructions)
                if checkSol == False:
                    print(f'\033[31m{checkSol}\033[0m')

                else:
                    #print(checkSol)
                    pass

                stat(solution=possibleSolution)
                solutionList.append([count, code, instructions, possibleSolution])


                #print((instructions * math.ceil(length/possibleSolution))[:length])
                break

        if viable == False:

            solution += length

            stat(solution=length)
            solutionList.append([count, code, instructions, length])



# validate solutionList

for entry in range(len(solutionList)):

    solutionListTemp = solutionList[entry]

    if entry+1 != solutionListTemp[0]:
        print(f'Count Error: {entry+1} - {solutionListTemp[0]} - {solutionListTemp[0]-entry+1}')
        print(solutionListTemp)

    if check(solutionListTemp[1], solutionListTemp[2]) == False:
        print(f'Validity Error: ')
        print(solutionListTemp[1])
        print((solutionListTemp[2] * math.ceil(len(solutionListTemp[1])/len(solutionListTemp[2])))[:len(solutionListTemp[1])])
        print(solutionListTemp)

    if solutionListTemp[3] != len(solutionListTemp[2]):
        print(f'Length error: {solutionListTemp[2]} - {solutionListTemp[3]}')
        print(solutionListTemp)


# solutions

testCount = 0

print(f'Solution: {solution}')
print(f'Code count: {len(data)}')
print(f'Average instructions per code: {round(solution/len(data), 2)}')
for i in range(len(solutionDict)):
    print(f'{i+1}: {solutionDict[i+1]}')
    testCount += (i+1)*solutionDict[i+1]

print(testCount)


# idea: iterate through possible solutions, then create temporary instructions and iterate through the code using the possible solution as mod
# not 6714, too low
# not 7338, too low
# not 7941

