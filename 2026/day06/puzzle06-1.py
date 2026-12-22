import math

path = '2026/day06/input.txt'

with open(path) as file:
    data = file.read().splitlines()


ids = {1:[47,30], 2:[29,59], 3:[56,35]}


# functions

def findInGrid(data):
    for y in range(length):

        for x in range(length):

            if grid[y][x] == data:

                return [x, y]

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
    #print(f'Pos: {x}')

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
    
#print(grid[0])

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



# part 2

vectors1 = [[ids[2][0] - ids[1][0], ids[2][1] - ids[1][1]], [ids[3][0] - ids[2][0], ids[3][1] - ids[2][1]], [ids[1][0] - ids[3][0], ids[1][1] - ids[3][1]]]

id1 = findInGrid(1)
id2 = findInGrid(2)
id3 = findInGrid(3)

print(id1)
print(id2)
print(id3)

vectors2 = [[id2[0] - id1[0], id2[1] - id1[1]], [id3[0] - id2[0], id3[1] - id2[1]], [id1[0] - id3[0], id1[1] - id3[1]]]

print(vectors1)
print(vectors2)


### idea part 1 ###
# solve from the outside to the inside (like a puzzle)
# 1. choose one corner
# 2. extend the edge to the next corners
# 3. every not assigned piece can be linked to one position via its connections

### ideas part 2 ###
# find vectors between the three given points
# find vectors between the points in the solved grid
# hopefully find a way to permute it (turning or flipping) that matches
# add the offsets of the points later

