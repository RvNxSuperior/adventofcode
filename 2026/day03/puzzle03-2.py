from tqdm import *

path = '2026/day03/input.txt'

with open(path) as file:
    data = file.read().splitlines()


# preprocessing (finding all trees and saving their coordinates)

MaxX = len(data[0])
MaxY = len(data)

treeList = []

for posY in range(MaxY):

    for posX in range(MaxX):

        if data[posY][posX] == '#':

            treeList.append([int(posX), int(posY)])



# processing

squareSetList = []
count = 0

for treeIndex1 in tqdm(range(len(treeList))):

    coordinates = [treeList[treeIndex1], None, None, None]

    vec = []

    for treeIndex2 in range(len(treeList)):

        if treeIndex1 != treeIndex2:

            coordinates[1] = treeList[treeIndex2]

            vec1 = [coordinates[1][0] - coordinates[0][0], coordinates[1][1] - coordinates[0][1]]
            vec2 = [vec1[1], -vec1[0]]
            vec3 = [vec1[0] + vec2[0], vec1[1] + vec2[1]]

            coordinates[2] = [coordinates[0][0] + vec2[0], coordinates[0][1] + vec2[1]]
            coordinates[3] = [coordinates[0][0] + vec3[0], coordinates[0][1] + vec3[1]]

            treeSet = {str(coordinates[0]), str(coordinates[1]), str(coordinates[2]), str(coordinates[3])}

            outOfBound = False

            for coordinate in coordinates:

                if 0 > coordinate[0] > MaxY or 0 > coordinate[1] > MaxX:

                    outOfBound = True

            if outOfBound == False and coordinates[2] in treeList and coordinates[3] in treeList:
                
                if treeSet not in squareSetList:

                    count += 1
                    squareSetList.append(treeSet)
                    #print(treeSet)
                



print(f'Solution: {count}')


# not 2038, too high