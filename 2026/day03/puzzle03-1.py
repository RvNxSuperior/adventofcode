path = '2026/day03/input.txt'

with open(path) as file:
    data = file.read().splitlines()


MaxX = len(data[0])
MaxY = len(data)

count = 0


for posY in range(MaxY - 1):

    #nah, gotta implement finding the trees first before iterating

    for posX in range(MaxX - 1):

        if data[posY][posX] == '#':

            for sideLength in range(1, min(MaxX - posX, MaxY - posY)):
            
                if data[posY][posX + sideLength] == '#' and data[posY + sideLength][posX] == '#' and data[posY + sideLength][posX + sideLength] == '#':
                    count += 1

print(f'Solution: {count}')