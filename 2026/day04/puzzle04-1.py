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

            for pos in positions:

                tempPos = pos % possibleSolution

                if temp[tempPos] == '?':

                    temp = temp[:tempPos] + positions[pos] + temp[tempPos+1:]

                    print(temp)

                elif temp[tempPos] == positions[pos]:

                    pass

                else:

                    viable = False

            if viable == True:

                count += possibleSolution
                print(viable)
                break

            else:
                print(viable)


            



print(f'Solution: {count}')
print(f'Code count: {len(data)}')
print(f'Average instructions per code: {round(count/len(data), 2)}')



# idea: iterate through possible solutions, then create temporary instructions and iterate through the code using the possible solution as mod
# not 6714, too low
# not 7338, too low