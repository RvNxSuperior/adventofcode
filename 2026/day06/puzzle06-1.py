import math

path = '2026/day06/input.txt'

with open(path) as file:
    data = file.read().splitlines()


# preprocessing

dataDict = dict()

for datapoint in data:

    datapoint = datapoint.split('-')
    datapoint1 = int(datapoint[0])
    datapoint2 = set(map(int, datapoint[1].split(',')))

    if datapoint1 in dataDict:

        dataDict[int(datapoint1)].update(datapoint2)

    else:

        dataDict.update({int(datapoint1):datapoint2})

    for i in datapoint2:

        if i in dataDict:

            dataDict[i].add(datapoint1)

        else:

            dataDict.update({i:{datapoint1}})

#print(dataDict)
print(f'Datapoint count: {len(dataDict)}')
print(f'Calculated side length: {math.sqrt(len(dataDict))}')

sideLength = int(math.sqrt(len(dataDict)))

connectionDict = {}

for datapoint in dataDict:

    length = len(dataDict[datapoint])

    if length in connectionDict:

        connectionDict[length].append(datapoint)

    else:

        connectionDict.update({length:[datapoint]})

dataSum = 0

for i in connectionDict:

    print(f'{i}: {len(connectionDict[i])}')

    dataSum += len(connectionDict[i])

print(f'Data Sum: {dataSum}')



# processing

# generate grid

grid = []

for y in range(sideLength):

    grid.append([None])

    for x in range(sideLength-1):

        grid[y].append([None])



print(f'Grid height: {len(grid)}')
print(f'Grid width: {len(grid[0])}')
print()

# solving

# first line

used = []

grid[0][0] = connectionDict[2][0]
previousMatch = connectionDict[2][0]
previousMatchSet = dataDict[previousMatch]
used.append(previousMatch)
#dataDict.pop(connectionDict[2][0])
#connectionDict[2].remove(connectionDict[2][0])

for x in range(1, sideLength-1):
    print(f'Pos: {x}')

    for possibleMatch in previousMatchSet:

        if possibleMatch in connectionDict[3] and possibleMatch not in used:

            grid[0][x] = possibleMatch
            previousMatch = possibleMatch
            previousMatchSet = dataDict[previousMatch]
            used.append(previousMatch)
            #connectionDict[3].remove(possibleMatch)
            #dataDict.pop(possibleMatch)

            break

for possibleMatch in previousMatchSet:

    if possibleMatch in connectionDict[2]:

        grid[0][sideLength-1] = possibleMatch
        previousMatch = possibleMatch
        previousMatchSet = dataDict[previousMatch]
        used.append(possibleMatch)
        #connectionDict[2].remove(possibleMatch)
        #dataDict.pop(possibleMatch)
    
print(grid[0])

# rest of grid

for y in range(sideLength-1):

    for x in range(sideLength):

        for possibleMatch in dataDict[grid[y][x]]:

            if possibleMatch in dataDict and possibleMatch not in used:

                grid[y+1][x] = possibleMatch
                used.append(possibleMatch)
                #connectionDict[len(dataDict[possibleMatch])].remove(possibleMatch)
                #dataDict.pop(possibleMatch)

                break



print(f'Height final: {len(grid)}')
print(f'Width final: {len(grid[1])}')

print(f'Solution: {grid[math.floor(sideLength/2)][math.floor(sideLength/2)]}')



### idea ###
# solve from the outside to the inside (like a puzzle)
# 1. choose one corner
# 2. extend the edge to the next corners
# 3. every not assigned piece can be linked to one position via its connections