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

            print()
            viable = True

            temp = '?' * possibleSolution

            for pos in range(length):

                tempPos = pos % possibleSolution

                if temp[tempPos] == '?':

                    if tempPos > 0:

                        temp = temp[:tempPos-1] + code[pos] + temp[tempPos:]

                    else:

                        temp = code[pos] + temp[1:]

                    print(temp)

                elif temp[tempPos] == code[pos]:

                    pass

                else:

                    viable = False

            if viable == True:

                count += possibleSolution
                print()
                break


            



print(f'Solution: {count}')



# idea: iterate through possible solutions, then create temporary instructions and iterate through the code using the possible solution as mod
