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

print(dataDict)
print(len(dataDict))
print(math.sqrt(len(dataDict)))

sideLength = int(math.sqrt(len(dataDict)))

connectionDict = {}

for datapoint in dataDict:

    length = len(dataDict[datapoint])

    if length in connectionDict:

        connectionDict[length].append(datapoint)

    else:

        connectionDict.update({length:[datapoint]})


for i in connectionDict:

    print(f'{i}: {len(connectionDict[i])}')


# processing

# generate grid

grid = []

for y in range(sideLength):

    grid.append([None])

    for x in range(sideLength):

        grid[y].append([None])

grid.pop(0)



# solving

grid[0][0] = connectionDict[2][0]

for x in range(1, sideLength-1):

    matched = False

    while matched == False:

        if grid[0][0] in 
    




### idea ###
# solve from the outside to the inside (like a puzzle)
# 1. choose one corner
# 2. extend the edge to the next corners
# 3. every not assigned piece can be linked to one position via its connections